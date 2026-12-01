import React from 'react';
import { ExternalLink, ShieldCheck, ChevronRight, AlertCircle, Lock } from 'lucide-react';

interface Props {
  onOpenMessage: () => void;
  scenario: string;
}

export const LandingPreview: React.FC<Props> = ({ onOpenMessage, scenario }) => {
  const getPreviewData = () => {
    switch (scenario) {
      case 'power-cut':
        return {
          title: 'Electricity Department Notice',
          subtitle: 'Urgent Disconnection Notice #EB-9014',
          preview: 'Your electricity service is scheduled for disconnection tonight at 9:30 PM due to unpaid dues.',
          action: 'VIEW BILL & PREVENT CUTOFF',
        };
      case 'customs-parcel':
        return {
          title: 'International Courier Notification',
          subtitle: 'Customs Clearance Pending #FDX-4109',
          preview: 'Shipment #IN-9921 detained at terminal. Clearance fee unpaid. Action needed within 2 hours.',
          action: 'VIEW SHIPMENT DETAILS',
        };
      default:
        return {
          title: 'Official Transaction Dispatch',
          subtitle: 'High-Value Account Activity Alert',
          preview: 'A payment of ₹1,85,000 was initiated from your primary account. If unauthorized, take action immediately.',
          action: 'OPEN SECURE MESSAGE',
        };
    }
  };

  const data = getPreviewData();

  return (
    <div className="min-h-screen bg-[#0A0D14] text-white flex flex-col justify-between p-4 sm:p-6 max-w-md mx-auto relative font-sans">
      {/* Simulation Watermark Banner */}
      <div className="bg-amber-500/15 border border-amber-500/30 text-amber-300 px-3 py-2 rounded-xl text-[11px] font-mono flex items-center gap-2 mb-4">
        <AlertCircle size={14} className="shrink-0 text-amber-400" />
        <span>SIMULATION — Safe Educational Cybersecurity Demo</span>
      </div>

      {/* Main Mobile Preview Card */}
      <div className="flex-1 flex flex-col justify-center">
        {/* System Notification Container */}
        <div className="bg-[#121722] border border-white/10 rounded-2xl p-5 shadow-2xl relative overflow-hidden">
          <div className="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-blue-500 via-indigo-500 to-purple-500" />

          {/* Sender Meta */}
          <div className="flex items-center justify-between mb-4">
            <div className="flex items-center gap-2.5">
              <div className="w-8 h-8 rounded-full bg-blue-600/20 text-blue-400 flex items-center justify-center font-bold text-xs border border-blue-500/30">
                <Lock size={14} />
              </div>
              <div>
                <h3 className="text-xs font-semibold text-white tracking-tight">{data.title}</h3>
                <p className="text-[10px] text-neutral-400 font-mono">Verified Dispatch Gateway</p>
              </div>
            </div>
            <span className="text-[10px] font-mono text-neutral-500">Just now</span>
          </div>

          {/* Preview Body */}
          <div className="mb-6">
            <h4 className="text-sm font-bold text-neutral-100 mb-1.5">{data.subtitle}</h4>
            <p className="text-xs text-neutral-400 leading-relaxed">{data.preview}</p>
          </div>

          {/* Action CTA Button */}
          <button
            onClick={onOpenMessage}
            className="w-full py-3.5 px-4 rounded-xl bg-blue-600 hover:bg-blue-500 active:bg-blue-700 text-white font-semibold text-xs tracking-wide flex items-center justify-center gap-2 shadow-lg shadow-blue-600/25 transition-all transform active:scale-[0.98]"
          >
            <span>{data.action}</span>
            <ChevronRight size={16} />
          </button>
        </div>

        {/* Psychological Urgency Cue Note */}
        <div className="mt-4 p-3 rounded-xl bg-white/[0.03] border border-white/5 text-[11px] text-neutral-400 text-center">
          <span className="text-neutral-300 font-medium">Why do people tap?</span> Attackers craft authentic preview titles that simulate banking and utility urgency to lower critical thinking.
        </div>
      </div>

      {/* Safety Footer */}
      <div className="pt-6 border-t border-white/5 text-center">
        <p className="text-[10px] text-neutral-500 font-mono">
          Controlled Sandbox • Never input passwords or OTPs on unverified links.
        </p>
      </div>
    </div>
  );
};

