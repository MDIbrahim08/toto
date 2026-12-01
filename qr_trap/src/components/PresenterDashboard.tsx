import React, { useState, useEffect } from 'react';
import { QRCodeSVG } from 'qrcode.react';
import { Copy, Check, Maximize2, Minimize2, ExternalLink, ShieldAlert, RefreshCw } from 'lucide-react';

interface Props {
  onStartSimulation: () => void;
  scenario: string;
  setScenario: (s: string) => void;
}

export const SCENARIOS = [
  { id: 'bank-debit', name: 'Unauthorized Debit of ₹1,85,000', amount: '₹1,85,000' },
  { id: 'power-cut', name: 'Urgent Electricity Disconnection', amount: '₹120' },
  { id: 'customs-parcel', name: 'FedEx Customs Detention Fee', amount: '₹1,450' }
];

export const PresenterDashboard: React.FC<Props> = ({ onStartSimulation, scenario, setScenario }) => {
  const [copied, setCopied] = useState(false);
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [targetUrl, setTargetUrl] = useState('');

  useEffect(() => {
    const origin = window.location.origin;
    const path = window.location.pathname;
    const url = `${origin}${path}?mode=mobile&scenario=${scenario}`;
    setTargetUrl(url);
  }, [scenario]);

  const handleCopy = () => {
    navigator.clipboard.writeText(targetUrl);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const toggleFullscreen = () => {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen().catch(() => {});
      setIsFullscreen(true);
    } else {
      document.exitFullscreen().catch(() => {});
      setIsFullscreen(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#07090E] text-white flex flex-col justify-between p-6 md:p-12 selection:bg-white selection:text-black">
      {/* Top Header */}
      <header className="flex items-center justify-between border-b border-white/10 pb-6">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-lg bg-white text-black flex items-center justify-center font-bold text-xl tracking-tighter">
            QR
          </div>
          <div>
            <h1 className="text-xl md:text-2xl font-bold tracking-tight">QR TRAP</h1>
            <p className="text-xs text-neutral-400 font-mono tracking-widest uppercase">
              Interactive Banking Fraud Awareness Simulation
            </p>
          </div>
        </div>

        <div className="flex items-center gap-3">
          <button
            onClick={toggleFullscreen}
            className="flex items-center gap-2 px-3.5 py-2 rounded-lg bg-neutral-900 border border-neutral-800 text-xs text-neutral-300 hover:text-white hover:border-neutral-700 transition-colors"
          >
            {isFullscreen ? <Minimize2 size={14} /> : <Maximize2 size={14} />}
            <span className="hidden sm:inline">{isFullscreen ? 'Exit Fullscreen' : 'Projector Mode'}</span>
          </button>

          <button
            onClick={onStartSimulation}
            className="flex items-center gap-2 px-4 py-2 rounded-lg bg-white text-black font-semibold text-xs hover:bg-neutral-200 transition-colors"
          >
            <ExternalLink size={14} />
            <span>Open Experience Directly</span>
          </button>
        </div>
      </header>

      {/* Main Presentation Stage */}
      <main className="my-auto py-12 flex flex-col lg:flex-row items-center justify-center gap-12 lg:gap-20">
        {/* Left: Projector QR Code Presentation Card */}
        <div className="flex flex-col items-center">
          <div className="bg-white p-7 rounded-3xl shadow-[0_0_80px_rgba(255,255,255,0.08)] border-4 border-neutral-200 flex flex-col items-center">
            {targetUrl && (
              <QRCodeSVG
                value={targetUrl}
                size={300}
                level="H"
                includeMargin={false}
                imageSettings={{
                  src: "data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='black'><path d='M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5'/></svg>",
                  x: undefined,
                  y: undefined,
                  height: 38,
                  width: 38,
                  excavate: true,
                }}
              />
            )}
          </div>

          <div className="mt-6 flex flex-col items-center text-center">
            <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-xs font-mono mb-2">
              <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
              LIVE SIMULATION ACTIVE
            </span>
            <p className="text-xl md:text-2xl font-semibold tracking-tight text-white mt-1">
              Scan using your smartphone camera
            </p>
            <p className="text-sm text-neutral-400 mt-1 max-w-sm">
              Point your native camera app at this code to join the live demonstration.
            </p>
          </div>
        </div>

        {/* Right: Presenter Control Panel & Forensic Metadata */}
        <div className="w-full max-w-md flex flex-col gap-6">
          {/* Target URL Card */}
          <div className="p-5 rounded-2xl bg-neutral-900/80 border border-neutral-800">
            <div className="flex items-center justify-between text-xs text-neutral-400 font-mono mb-2">
              <span>DEPLOYED DESTINATION URL</span>
              <span className="text-neutral-500">HTTPS / ENCRYPTED</span>
            </div>
            <div className="flex items-center gap-2 bg-black/60 p-3 rounded-xl border border-neutral-800 font-mono text-xs text-neutral-300 break-all select-all">
              <span className="truncate flex-1">{targetUrl}</span>
              <button
                onClick={handleCopy}
                className="shrink-0 p-1.5 rounded-lg bg-neutral-800 hover:bg-neutral-700 text-neutral-200 transition-colors"
                title="Copy Link"
              >
                {copied ? <Check size={14} className="text-emerald-400" /> : <Copy size={14} />}
              </button>
            </div>
          </div>

          {/* Scenario Selector */}
          <div className="p-5 rounded-2xl bg-neutral-900/80 border border-neutral-800">
            <label className="block text-xs text-neutral-400 font-mono mb-3">
              DEMONSTRATION VECTOR SCENARIO
            </label>
            <div className="flex flex-col gap-2">
              {SCENARIOS.map((s) => (
                <button
                  key={s.id}
                  onClick={() => setScenario(s.id)}
                  className={`text-left p-3 rounded-xl text-xs font-medium transition-all flex items-center justify-between border ${
                    scenario === s.id
                      ? 'bg-white text-black border-white shadow-lg'
                      : 'bg-black/40 text-neutral-400 border-neutral-800 hover:border-neutral-700 hover:text-white'
                  }`}
                >
                  <span className="font-semibold">{s.name}</span>
                  <span className="font-mono text-[11px] opacity-75">{s.amount}</span>
                </button>
              ))}
            </div>
          </div>

          {/* Educational Disclaimer */}
          <div className="p-4 rounded-xl bg-amber-500/10 border border-amber-500/20 flex gap-3 text-amber-200/90 text-xs leading-relaxed">
            <ShieldAlert size={18} className="shrink-0 mt-0.5 text-amber-400" />
            <div>
              <span className="font-semibold block text-amber-300 mb-0.5">Strict Educational Boundary</span>
              This simulation executes in a sandbox. No financial institutions are impersonated, no credentials are stored, and no actual transactions occur.
            </div>
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="flex flex-col sm:flex-row items-center justify-between border-t border-white/10 pt-6 text-xs text-neutral-500 font-mono">
        <div>Cybersecurity Awareness Series • University Interactive Lab</div>
        <div className="mt-2 sm:mt-0 flex items-center gap-4">
          <span>National Helpline: <strong className="text-neutral-300">1930</strong></span>
          <span>Reporting: <strong className="text-neutral-300">cybercrime.gov.in</strong></span>
        </div>
      </footer>
    </div>
  );
};

