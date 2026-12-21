#!/usr/bin/env python3
"""Set up / update the RRT Firebase backend with a service-account key.

  python3 tools/firebase_setup.py KEY.json config            # print the web config (apiKey, projectId)
  python3 tools/firebase_setup.py KEY.json rules             # publish firestore.rules
  python3 tools/firebase_setup.py KEY.json data DATA.json    # upload the medication data (content/drugs)
  python3 tools/firebase_setup.py KEY.json admin EMAIL       # make that account the admin (they sign up in the app first)
  python3 tools/firebase_setup.py KEY.json users             # list accounts and their status

The key and the medication data are private: keep them out of this repo.
"""
import base64, json, sys, time, os
import requests
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding

SCOPES = "https://www.googleapis.com/auth/cloud-platform https://www.googleapis.com/auth/firebase https://www.googleapis.com/auth/datastore https://www.googleapis.com/auth/identitytoolkit"


def b64(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=")


def access_token(sa):
    now = int(time.time())
    head = b64(json.dumps({"alg": "RS256", "typ": "JWT"}).encode())
    claim = b64(json.dumps({"iss": sa["client_email"], "scope": SCOPES, "aud": sa["token_uri"], "iat": now, "exp": now + 3600}).encode())
    key = serialization.load_pem_private_key(sa["private_key"].encode(), password=None)
    sig = b64(key.sign(head + b"." + claim, padding.PKCS1v15(), hashes.SHA256()))
    r = requests.post(sa["token_uri"], data={"grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer", "assertion": (head + b"." + claim + b"." + sig).decode()})
    r.raise_for_status()
    return r.json()["access_token"]


def main():
    sa = json.load(open(sys.argv[1]))
    cmd = sys.argv[2]
    pid = sa["project_id"]
    s = requests.Session()
    s.headers["Authorization"] = "Bearer " + access_token(sa)
    s.headers["x-goog-user-project"] = pid
    docs = f"https://firestore.googleapis.com/v1/projects/{pid}/databases/(default)/documents"

    def ok(r):
        if not r.ok:
            sys.exit(f"{r.status_code} {r.text[:800]}")
        return r.json() if r.text else {}

    if cmd == "config":
        apps = ok(s.get(f"https://firebase.googleapis.com/v1beta1/projects/{pid}/webApps")).get("apps", [])
        if not apps:
            ok(s.post(f"https://firebase.googleapis.com/v1beta1/projects/{pid}/webApps", json={"displayName": "RRT"}))
            time.sleep(8)
            apps = ok(s.get(f"https://firebase.googleapis.com/v1beta1/projects/{pid}/webApps")).get("apps", [])
        cfg = ok(s.get(f"https://firebase.googleapis.com/v1beta1/projects/{pid}/webApps/{apps[0]['appId']}/config"))
        print(json.dumps({"apiKey": cfg["apiKey"], "projectId": cfg["projectId"]}))
    elif cmd == "rules":
        src = open(os.path.join(os.path.dirname(__file__), "..", "firestore.rules")).read()
        rs = ok(s.post(f"https://firebaserules.googleapis.com/v1/projects/{pid}/rulesets",
                       json={"source": {"files": [{"name": "firestore.rules", "content": src}]}}))
        name = f"projects/{pid}/releases/cloud.firestore"
        r = s.patch(f"https://firebaserules.googleapis.com/v1/{name}", json={"release": {"name": name, "rulesetName": rs["name"]}})
        if r.status_code == 404:
            r = s.post(f"https://firebaserules.googleapis.com/v1/projects/{pid}/releases", json={"name": name, "rulesetName": rs["name"]})
        ok(r)
        print("rules published:", rs["name"])
    elif cmd == "data":
        txt = open(sys.argv[3]).read()
        json.loads(txt)
        ok(s.patch(f"{docs}/content/drugs", json={"fields": {"json": {"stringValue": txt}, "updated": {"timestampValue": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}}}))
        print("data uploaded", len(txt), "bytes")
    elif cmd == "admin":
        email = sys.argv[3]
        u = ok(s.post(f"https://identitytoolkit.googleapis.com/v1/projects/{pid}/accounts:lookup", json={"email": [email]})).get("users")
        if not u:
            sys.exit("No account with that email yet: sign up in the app first.")
        uid = u[0]["localId"]
        ok(s.patch(f"{docs}/users/{uid}?updateMask.fieldPaths=email&updateMask.fieldPaths=status&updateMask.fieldPaths=role",
                   json={"fields": {"email": {"stringValue": email}, "status": {"stringValue": "approved"}, "role": {"stringValue": "admin"}}}))
        print("admin:", email, uid)
    elif cmd == "users":
        for d in ok(s.get(f"{docs}/users?pageSize=300")).get("documents", []):
            f = {k: list(v.values())[0] for k, v in d.get("fields", {}).items()}
            print(d["name"].split("/")[-1], f.get("email"), f.get("name"), f.get("status"), f.get("role", ""))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
