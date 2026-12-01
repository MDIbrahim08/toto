import React, { useState, useEffect } from 'react';
import { PresenterDashboard } from './components/PresenterDashboard';
import { LandingPreview } from './components/LandingPreview';
import { BankingAlert } from './components/BankingAlert';
import { SecurityReveal } from './components/SecurityReveal';

export type Step = 'presenter' | 'preview' | 'alert' | 'reveal';

export default function App() {
  const [step, setStep] = useState<Step>('presenter');
  const [scenario, setScenario] = useState<string>('bank-debit');

  useEffect(() => {
    // Detect if entered via scanned QR code with parameters
    const params = new URLSearchParams(window.location.search);
    const mode = params.get('mode');
    const scen = params.get('scenario');

    if (scen) {
      setScenario(scen);
    }

    if (mode === 'mobile') {
      setStep('preview');
    }
  }, []);

  return (
    <div className="w-full min-h-screen bg-[#07090E] text-slate-100 flex flex-col justify-center">
      {step === 'presenter' && (
        <PresenterDashboard
          onStartSimulation={() => setStep('preview')}
          scenario={scenario}
          setScenario={setScenario}
        />
      )}

      {step === 'preview' && (
        <LandingPreview
          onOpenMessage={() => setStep('alert')}
          scenario={scenario}
        />
      )}

      {step === 'alert' && (
        <BankingAlert
          onReveal={() => setStep('reveal')}
          scenario={scenario}
        />
      )}

      {step === 'reveal' && (
        <SecurityReveal
          onReset={() => setStep('preview')}
          onPresenterDashboard={() => setStep('presenter')}
        />
      )}
    </div>
  );
}

