import React, { useState, useEffect } from 'react';
import { ShieldCheck, AlertTriangle, ArrowDownRight, Clock, Info, ShieldAlert, PhoneCall } from 'lucide-react';

interface Props {
  onReveal: () => void;
  scenario: string;
}

export const BankingAlert: React.FC<Props> = ({ onReveal, scenario }) => {
  const [secondsLeft, setSecondsLeft] = useState(299); // 4:59 countdown

  useEffect(() => {
    const timer = setInterval(() => {
      setSecondsLeft((s) => (s > 0 ? s - 1 : 0));
    }, 1000);
    return () => clearInterval(timer);
  }, []);

  const formatTimer = (totalSec: number) => {
    const m = Math.floor(totalSec / 60);
    const s = totalSec % 60;
    return `${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`;
  };

  const getDetails = () => {
    switch (scenario) {
      case 'power-cut':
        return {
          header: 'STATE POWER DISTRIBUTION CORP',
          accountType: 'Consumer ID #9084 1102',
          amount: '₹ 120.00',
          status: 'SERVICE DISCONNECTION IMMINENT',
          to: 'Late Bill Settlement Gateway',
          subtext: 'Your power grid connection will be suspended automatically at 9:30 PM tonight.',
        };
      case 'customs-parcel':
        return {
          header: 'EXPRESS CARRIER IMPORT CLEARANCE',
          accountType: 'Consignment #FDX-88219-IN',
          amount: '₹ 1,450.00',
          status: 'BORDER DETENTION NOTICE',
          to: 'Central Customs Bond Warehouse',
          subtext: 'High-value overseas parcel detained. Mandatory duty release required.',
        };
      default:
        return {
          header: 'SECUREBANK DEMO ALERT',
          accountType: 'Savings Account •• 4902',
          amount: '₹ 1,85,000.00',
          status: 'DEBITED — PENDING CLEARANCE',
          to: 'Global Crypto Merchant Ltd.',
          subtext: 'An unauthorized high-value transfer was initiated from your registered mobile device.',
        };
    }
  };

  const details = getDetails();

  return (
    <div className="min-h-screen bg-[#090C15] text-slate-100 flex flex-col justify-between p-4 sm:p-6 max-w-md mx-auto relative font-sans">
      {/* Explicit Simulation Watermark */}
      <div className="bg-red-500/15 border border-red-500/30 text-red-300 px-3.5 py-2 rounded-xl text-xs font-mono flex items-center justify-between mb-4">
        <div className="flex items-center gap-2">
          <ShieldAlert size={14} className="shrink-0 text-red-400" />
          <span className="font-semibold">SIMULATION MODE ACTIVE</span>
        </div>
        <span className="text-[10px] opacity-75">No Real Funds</span>
      </div>

      <div className="flex-1 flex flex-col justify-center gap-4">
        {/* Fintech Banking Header */}
        <div className="flex items-center justify-between px-1">
          <div className="flex items-center gap-2">
            <div className="w-7 h-7 rounded-lg bg-red-600 flex items-center justify-center font-bold text-white text-xs">
              S
            </div>
            <span className="font-bold text-xs tracking-wider text-neutral-300 uppercase">
              {details.header}
            </span>
          </div>
          <span className="text-[10px] font-mono text-neutral-400">REF #8892-TXN</span>
        </div>

        {/* Transaction Debit Card */}
        <div className="bg-[#111726] border border-white/10 rounded-2xl p-6 shadow-2xl relative overflow-hidden">
          {/* Subtle Red Top Gradient */}
          <div className="absolute top-0 left-0 right-0 h-1 bg-red-600" />

          <div className="flex items-center justify-between text-xs text-neutral-400 mb-2">
            <span>{details.accountType}</span>
            <span className="text-red-400 font-mono font-semibold text-[11px] flex items-center gap-1">
              <ArrowDownRight size={14} />
              DEBIT
            </span>
          </div>

          <div className="text-3xl font-extrabold text-white tracking-tight my-2">
            {details.amount}
          </div>

          <div className="text-xs text-neutral-400 pb-4 border-b border-white/5">
            Recipient: <span className="text-neutral-200 font-medium">{details.to}</span>
          </div>

          {/* Artificial Urgency Countdown Box */}
          <div className="mt-4 p-3 rounded-xl bg-red-500/10 border border-red-500/20 flex items-center justify-between">
            <div className="flex items-center gap-2 text-xs text-red-300">
              <Clock size={14} className="text-red-400 animate-pulse" />
              <span>Auto-Settlement In:</span>
            </div>
            <span className="font-mono font-bold text-red-400 text-sm tracking-wider">
              {formatTimer(secondsLeft)}
            </span>
          </div>

          <p className="text-[11px] text-neutral-400 mt-3 leading-relaxed">
            {details.subtext}
          </p>
        </div>

        {/* Action Buttons: The Trap & The Reveal */}
        <div className="flex flex-col gap-2.5 mt-2">
          <button
            onClick={onReveal}
            className="w-full py-3.5 px-4 rounded-xl bg-red-600 hover:bg-red-500 active:bg-red-700 text-white font-bold text-xs tracking-wider uppercase flex items-center justify-center gap-2 shadow-lg shadow-red-600/30 transition-all"
          >
            <ShieldAlert size={16} />
            <span>Dispute &amp; Stop Transfer</span>
          </button>

          <button
            onClick={onReveal}
            className="w-full py-3 px-4 rounded-xl bg-white/5 hover:bg-white/10 text-neutral-300 font-medium text-xs flex items-center justify-center gap-2 transition-all border border-white/10"
          >
            <Info size={14} />
            <span>Discover How This Scam Operates</span>
          </button>
        </div>

        {/* Psychological Anatomy Callout */}
        <div className="p-3.5 rounded-xl bg-white/[0.02] border border-white/5 text-[11px] text-neutral-400 leading-relaxed">
          <strong className="text-neutral-200">The Fear Engine:</strong> Attackers present simulated large unauthorized debits so that adrenaline bypasses rational verification, forcing victims to click dispute links without checking the URL.
        </div>
      </div>

      {/* Footer */}
      <div className="pt-4 border-t border-white/5 text-center text-[10px] text-neutral-500 font-mono">
        Educational Demonstration • Department of Cybersecurity
      </div>
    </div>
  );
};

