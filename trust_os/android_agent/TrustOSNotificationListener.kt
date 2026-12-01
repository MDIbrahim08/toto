package com.trustos.guardian

import android.app.Notification
import android.content.Intent
import android.service.notification.NotificationListenerService
import android.service.notification.StatusBarNotification
import android.util.Log
import java.net.HttpURLConnection
import java.net.URL
import org.json.JSONObject
import kotlin.concurrent.thread

/**
 * TrustOSNotificationListener
 * ===========================
 * Zero-API, Non-Invasive Android Background Service.
 * Automatically intercepts incoming SMS, WhatsApp, and Banking notification banners
 * without requiring READ_SMS, Gmail API, or banking permissions.
 */
class TrustOSNotificationListener : NotificationListenerService() {

    companion object {
        private const val TAG = "TrustOS-QLLM"
        // Point to local on-device daemon or TrustOS Gateway
        private const val TRUSTOS_GATEWAY_URL = "http://127.0.0.1:8000/api/simulate/notification"

        private val MONITORED_PACKAGES = setOf(
            "com.google.android.apps.messaging", // Google Messages (SMS)
            "com.android.mms",                   // Stock Android SMS
            "com.whatsapp",                      // WhatsApp
            "com.google.android.gm"              // Gmail
        )
    }

    override fun onNotificationPosted(sbn: StatusBarNotification) {
        val packageName = sbn.packageName ?: return
        if (packageName !in MONITORED_PACKAGES) return

        val extras = sbn.notification.extras
        val sender = extras.getString(Notification.EXTRA_TITLE) ?: "Unknown Sender"
        val messageText = extras.getCharSequence(Notification.EXTRA_TEXT)?.toString() ?: return

        Log.d(TAG, "Intercepted banner from $packageName ($sender)")

        // Analyze in Q-LLM Quarantine Sandbox asynchronously
        thread {
            val isScam = analyzeWithQLLM(packageName, sender, messageText)
            if (isScam) {
                // Trigger SYSTEM_ALERT_WINDOW Floating Cognitive Cool-Down Overlay
                val overlayIntent = Intent(this, CognitiveCoolDownOverlay::class.java).apply {
                    putExtra("sender", sender)
                    putExtra("message", messageText)
                }
                startService(overlayIntent)
            }
        }
    }

    private fun analyzeWithQLLM(appSource: String, sender: String, message: String): Boolean {
        // Fast on-device heuristic pre-check (runs in <1ms offline)
        val lower = message.lowercase()
        val urgencyHits = listOf("tonight", "disconnected", "urgent", "arrest", "immediately", "2 hours")
            .count { lower.contains(it) }
        val trapHits = listOf("upi", "pay rs", "transfer", "otp", "customs", "verification officer")
            .count { lower.contains(it) }

        if (urgencyHits >= 1 && trapHits >= 1) {
            return true
        }

        // Optional: Deep semantic check via TrustOS Dual-Agent Gateway
        return try {
            val url = URL(TRUSTOS_GATEWAY_URL)
            val conn = (url.openConnection() as HttpURLConnection).apply {
                requestMethod = "POST"
                setRequestProperty("Content-Type", "application/json")
                doOutput = true
                connectTimeout = 2000
                readTimeout = 4000
            }
            val payload = JSONObject().apply {
                put("app_source", appSource)
                put("sender", sender)
                put("message", message)
            }
            conn.outputStream.use { it.write(payload.toString().toByteArray()) }
            val responseText = conn.inputStream.bufferedReader().readText()
            JSONObject(responseText).optBoolean("is_scam", false)
        } catch (e: Exception) {
            Log.w(TAG, "Offline fallback active: ${e.message}")
            urgencyHits >= 2
        }
    }
}

