package com.trustos.guardian

import android.app.Service
import android.content.Intent
import android.graphics.Color
import android.graphics.PixelFormat
import android.os.Build
import android.os.CountDownTimer
import android.os.IBinder
import android.view.Gravity
import android.view.WindowManager
import android.widget.Button
import android.widget.LinearLayout
import android.widget.TextView

/**
 * CognitiveCoolDownOverlay
 * ========================
 * Renders the floating SYSTEM_ALERT_WINDOW reflection screen (10-second timer)
 * directly over any active app when a high-risk panic scam is intercepted.
 */
class CognitiveCoolDownOverlay : Service() {

    private var windowManager: WindowManager? = null
    private var overlayView: LinearLayout? = null

    override fun onBind(intent: Intent?): IBinder? = null

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        val sender = intent?.getStringExtra("sender") ?: "Unknown"
        showOverlay(sender)
        return START_NOT_STICKY
    }

    private fun showOverlay(sender: String) {
        if (overlayView != null) return
        windowManager = getSystemService(WINDOW_SERVICE) as WindowManager

        val layoutType = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
        } else {
            @Suppress("DEPRECATION")
            WindowManager.LayoutParams.TYPE_PHONE
        }

        val params = WindowManager.LayoutParams(
            WindowManager.LayoutParams.MATCH_PARENT,
            WindowManager.LayoutParams.MATCH_PARENT,
            layoutType,
            WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE,
            PixelFormat.TRANSLUCENT
        )
        params.gravity = Gravity.CENTER

        overlayView = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER
            setBackgroundColor(Color.parseColor("#EE0F172A"))
            setPadding(64, 64, 64, 64)

            val title = TextView(context).apply {
                text = "🛡️ TrustOS Cognitive Cool-Down"
                textSize = 22f
                setTextColor(Color.parseColor("#60A5FA"))
            }

            val timerText = TextView(context).apply {
                text = "10"
                textSize = 48f
                setTextColor(Color.WHITE)
                setPadding(0, 32, 0, 32)
            }

            val guidance = TextView(context).apply {
                text = "Panic alert from $sender intercepted.\nGenuine banks and electricity boards NEVER demand urgent UPI transfers via SMS."
                textSize = 15f
                setTextColor(Color.parseColor("#CBD5E1"))
            }

            val dismissBtn = Button(context).apply {
                text = "Defuse & Close (Wait 10s)"
                isEnabled = false
                setOnClickListener {
                    removeOverlay()
                    stopSelf()
                }
            }

            addView(title)
            addView(timerText)
            addView(guidance)
            addView(dismissBtn)

            object : CountDownTimer(10000, 1000) {
                override fun onTick(millisUntilFinished: Long) {
                    timerText.text = "${millisUntilFinished / 1000}"
                }

                override fun onFinish() {
                    timerText.text = "✓"
                    dismissBtn.text = "🛡️ Safe to Dismiss & Block"
                    dismissBtn.isEnabled = true
                }
            }.start()
        }

        windowManager?.addView(overlayView, params)
    }

    private fun removeOverlay() {
        overlayView?.let {
            windowManager?.removeView(it)
            overlayView = null
        }
    }
}

