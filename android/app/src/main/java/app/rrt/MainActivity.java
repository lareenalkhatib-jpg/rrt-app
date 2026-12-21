package app.rrt;

import android.app.Activity;
import android.content.Intent;
import android.net.ConnectivityManager;
import android.net.NetworkInfo;
import android.net.Uri;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

/**
 * Opens the live RRT web app so every update on the website reaches the phone
 * without reinstalling. The website's service worker keeps a copy for offline
 * use (with the approved person's data); if the live site can't be reached at
 * all, the copy bundled in the APK is shown, which only has the sign-in screen.
 */
public class MainActivity extends Activity {
    private static final String LIVE_HOST = "lareenalkhatib-jpg.github.io";
    private static final String LIVE_URL = "https://" + LIVE_HOST + "/rrt-app/";
    private static final String LOCAL_URL = "file:///android_asset/www/index.html";
    private static final long LIVE_TIMEOUT_MS = 8000;

    private WebView web;
    private boolean usingLocal;
    private final Handler handler = new Handler(Looper.getMainLooper());
    private final Runnable fallback = this::loadLocal;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        web = new WebView(this);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(true);
        s.setCacheMode(WebSettings.LOAD_DEFAULT);
        s.setUserAgentString(s.getUserAgentString() + " RRTApp");
        web.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                Uri u = r.getUrl();
                if ("file".equals(u.getScheme())) return false;
                if (LIVE_HOST.equals(u.getHost()) && u.getPath() != null && u.getPath().startsWith("/rrt-app/")
                        && !u.getPath().endsWith(".apk")) return false;
                if (r.isForMainFrame() && !r.hasGesture()) {
                    // A redirect we didn't ask for (e.g. hospital Wi-Fi login page): use the bundled copy.
                    loadLocal();
                    return true;
                }
                try { startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (Exception ignored) { }
                return true;
            }

            @Override
            public void onPageFinished(WebView v, String url) {
                handler.removeCallbacks(fallback);
            }

            @Override
            public void onReceivedError(WebView v, WebResourceRequest r, WebResourceError e) {
                if (r.isForMainFrame()) loadLocal();
            }
        });
        setContentView(web);
        if (state != null) web.restoreState(state);
        else loadLive(); // offline, the website's saved copy (service worker) answers
    }

    private boolean online() {
        try {
            ConnectivityManager cm = (ConnectivityManager) getSystemService(CONNECTIVITY_SERVICE);
            NetworkInfo n = cm == null ? null : cm.getActiveNetworkInfo();
            return n != null && n.isConnected();
        } catch (Exception e) {
            return true;
        }
    }

    private void loadLive() {
        usingLocal = false;
        if (online()) handler.postDelayed(fallback, LIVE_TIMEOUT_MS);
        web.loadUrl(LIVE_URL);
    }

    private void loadLocal() {
        handler.removeCallbacks(fallback);
        if (usingLocal) return;
        usingLocal = true;
        web.stopLoading();
        web.loadUrl(LOCAL_URL);
    }

    @Override
    protected void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        web.saveState(out);
    }

    @Override
    protected void onDestroy() {
        handler.removeCallbacks(fallback);
        super.onDestroy();
    }

    @Override
    public void onBackPressed() {
        web.evaluateJavascript(
            "(function(){if(window.rrtBack)return window.rrtBack();var d=document.querySelector('dialog[open]');if(d){d.close();return true}return false})()",
            r -> { if (!"true".equals(r)) finish(); });
    }
}
