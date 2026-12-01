import React from 'react';
import { ShieldCheck, AlertOctagon, CheckCircle2, Phone, Globe, ArrowLeft, RefreshCw, KeyRound, Timer, QrCode } from 'lucide-react';

interface Props {
  onReset: () => void;
  onPresenterDashboard: () => void;
}

export const SecurityReveal: React.FC<Props> = ({ onReset, onPresenterDashboard }) => {
  return (
    <div className="min-h-screen bg-[#07090F] text-slate-100 flex flex-col justify-between p-4 sm:p-8 max-w-2xl mx-auto font-sans">
      {/* Top Banner Alert */}
      <div className="text-center pt-4 pb-6 border-b border-white/10">
        <div className="inline-flex items-center justify-center w-14 h-14 rounded-2xl bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 mb-3 shadow-[0_0_30px_rgba(16,185,129,0.15)]">
          <ShieldCheck size={28} />
        </div>
        <div className="inline-block px-3 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-xs font-mono font-bold mb-2">
          SIMULATION COMPLETED SAFELY
        </div>
        <h1 className="text-2xl sm:text-3xl font-extrabold tracking-tight text-white">
          STOP. You Just Entered a Trap.
        </h1>
        <p className="text-xs sm:text-sm text-neutral-400 mt-2 max-w-lg mx-auto leading-relaxed">
          In a live fraud scenario, tapping that dispute button would have redirected you to an unverified phishing portal or triggered an unauthorized UPI payment deep-link.
        </p>
      </div>

      {/* 4-Step Forensic Breakdown */}
      <div className="py-6 flex flex-col gap-4">
        <h2 className="text-xs font-mono tracking-wider text-neutral-400 uppercase font-semibold">
          Anatomy of This Attack Vector
        </h2>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
          {/* Step 1 */}
          <div className="p-4 rounded-xl bg-[#101522] border border-white/5 flex flex-col justify-between">
            <div>
              <div className="flex items-center gap-2 text-xs font-mono text-neutral-400 mb-2">
                <span className="w-5 h-5 rounded-full bg-blue-500/20 text-blue-400 flex items-center justify-center font-bold text-[10px]">1</span>
                <span>PHYSICAL QR VECTOR</span>
              </div>
              <h3 className="text-sm font-bold text-white mb-1">Opaque Destination</h3>
              <p className="text-xs text-neutral-400 leading-relaxed">
                QR codes are black-box visual scripts. Humans cannot read a QR code with their eyes, enabling malicious actors to mask domain spoofing.
              </p>
            </div>
          </div>

          {/* Step 2 */}
          <div className="p-4 rounded-xl bg-[#101522] border border-white/5 flex flex-col justify-between">
            <div>
              <div className="flex items-center gap-2 text-xs font-mono text-neutral-400 mb-2">
                <span className="w-5 h-5 rounded-full bg-blue-500/20 text-blue-400 flex items-center justify-center font-bold text-[10px]">2</span>
                <span>DECEPTIVE PREVIEWS</span>
              </div>
              <h3 className="text-sm font-bold text-white mb-1">Brand Impersonation</h3>
              <p className="text-xs text-neutral-400 leading-relaxed">
                Attackers use clean cards and familiar layout badges ("Secure Dispatch") to trick users into believing the link is a legitimate bank server.
              </p>
            </div>
          </div>

          {/* Step 3 */}
          <div className="p-4 rounded-xl bg-[#101522] border border-white/5 flex flex-col justify-between">
            <div>
              <div className="flex items-center gap-2 text-xs font-mono text-neutral-400 mb-2">
                <span className="w-5 h-5 rounded-full bg-amber-500/20 text-amber-400 flex items-center justify-center font-bold text-[10px]">3</span>
                <span>PSYCHOLOGICAL PANIC</span>
              </div>
              <h3 className="text-sm font-bold text-white mb-1">Urgency &amp; High Stakes</h3>
              <p className="text-xs text-neutral-400 leading-relaxed">
                Displaying a countdown timer and a ₹1,85,000 debit creates panic. Victims rush to click "Dispute" without checking the address bar.
              </p>
            </div>
          </div>

          {/* Step 4 */}
          <div className="p-4 rounded-xl bg-[#101522] border border-white/5 flex flex-col justify-between">
            <div>
              <div className="flex items-center gap-2 text-xs font-mono text-neutral-400 mb-2">
                <span className="w-5 h-5 rounded-full bg-red-500/20 text-red-400 flex items-center justify-center font-bold text-[10px]">4</span>
                <span>THE HARVEST TRAP</span>
              </div>
              <h3 className="text-sm font-bold text-white mb-1">Credential Exploitation</h3>
              <p className="text-xs text-neutral-400 leading-relaxed">
                Real attackers solicit OTPs, passwords, or approve silent recurring UPI auto-debit mandates disguised as refund verifications.
              </p>
            </div>
          </div>
        </div>

        {/* Essential Rules of Digital Defense */}
        <div className="mt-2 p-5 rounded-2xl bg-gradient-to-br from-emerald-950/20 to-blue-950/20 border border-emerald-500/20">
          <h3 className="text-xs font-mono font-bold tracking-wider text-emerald-400 uppercase mb-3 flex items-center gap-2">
            <CheckCircle2 size={16} />
            3 Golden Rules of Financial Self-Defense
          </h3>
          <ul className="flex flex-col gap-2.5 text-xs text-neutral-300">
            <li className="flex items-start gap-2">
              <span className="font-bold text-emerald-400 shrink-0">•</span>
              <span><strong>You NEVER scan a QR code to receive money.</strong> QR codes are exclusively for initiating outgoing payments or sharing URLs.</span>
            </li>
            <li className="flex items-start gap-2">
              <span className="font-bold text-emerald-400 shrink-0">•</span>
              <span><strong>Enforce the 10-Second Cognitive Cool-Down.</strong> When an alert triggers adrenaline, step back and verify through your official bank application independently.</span>
            </li>
            <li className="flex items-start gap-2">
              <span className="font-bold text-emerald-400 shrink-0">•</span>
              <span><strong>Never share OTPs or enter your UPI PIN</strong> under the promise of "disputing a charge" or "canceling a debit".</span>
            </li>
          </ul>
        </div>

        {/* National Cybercrime Helplines */}
        <div className="p-4 rounded-xl bg-neutral-900 border border-neutral-800 flex flex-col sm:flex-row items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-red-600/20 text-red-400 border border-red-500/20 flex items-center justify-center">
              <Phone size={18} />
            </div>
            <div>
              <div className="text-xs font-bold text-white">National Cyber Fraud Helpline</div>
              <div className="text-xs text-neutral-400">Dial <strong className="text-white font-mono text-sm">1930</strong> immediately after any suspicious transaction</div>
            </div>
          </div>

          <a
            href="https://cybercrime.gov.in"
            target="_blank"
            rel="noopener noreferrer"
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-neutral-800 hover:bg-neutral-700 text-xs font-mono text-neutral-300 transition-colors"
          >
            <Globe size={13} />
            <span>cybercrime.gov.in</span>
          </a>
        </div>
      </div>

      {/* Navigation Buttons */}
      <div className="pt-4 border-t border-white/10 flex flex-col sm:flex-row gap-3">
        <button
          onClick={onReset}
          className="flex-1 py-3 px-4 rounded-xl bg-white text-black font-bold text-xs flex items-center justify-center gap-2 hover:bg-neutral-200 transition-all"
        >
          <RefreshCw size={14} />
          <span>Test Another Scenario</span>
        </button>

        <button
          onClick={onPresenterDashboard}
          className="py-3 px-5 rounded-xl bg-neutral-900 border border-neutral-800 hover:bg-neutral-800 text-neutral-300 font-medium text-xs flex items-center justify-center gap-2 transition-all"
        >
          <ArrowLeft size={14} />
          <span>Return to Presenter Screen</span>
        </button>
      </div>
    </div>
  );
};

