"use client"

import React from "react"
import GlassFolder from "@/components/ui/glass-folder-cards"
import LinearCard from "@/components/ui/linear-card"
import { FlowButton } from "@/components/ui/flow-button"

const preview = {
  galleryNew: { src: "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?auto=format&fit=crop&w=1000&q=80" },
  globe: { src: "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?auto=format&fit=crop&w=1000&q=80" },
  mousetrail: { src: "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?auto=format&fit=crop&w=1000&q=80" },
}

const items = [
  {
    id: 1,
    url: preview.galleryNew,
    title: "Q-LLM Quarantine Sandbox",
    description:
      "TrustOS isolates every incoming SMS, WhatsApp banner, and PDF inside TrustLevel.QUARANTINED with zero tool or payment permissions before the Privileged LLM ever plans an action.",
    tags: ["Zero-API", "Quarantine", "Q-LLM", "On-Device", "CaMeL"],
  },
  {
    id: 2,
    url: preview.globe,
    title: "10s Cognitive Cool-Down",
    description:
      "Interrupts artificial urgency and digital arrest threats with a floating 10-second Cognitive Cool-Down overlay and Linguistic Manipulation X-Ray Heatmap before impulsive UPI transfers occur.",
    tags: ["10s Shield", "X-Ray", "Stress 95%", "UPI Guard", "Toto"],
  },
  {
    id: 3,
    url: preview.mousetrail,
    title: "Denning IFC & SHA-256 Enclave",
    description:
      "Every data flow is mathematically enforced by Dorothy Denning's Information Flow Control lattice and sealed inside a tamper-evident SHA-256 hardware enclave.",
    tags: ["Denning IFC", "SHA-256", "7/7 Verified", "Enclave", "$0.00"],
  },
]

export function ComponentDemo() {
  return (
    <div className="flex gap-4">
      <LinearCard items={items} />
    </div>
  )
}

export function FlowButtonDemo() {
  return (
    <div className="flex min-h-screen items-center justify-center bg-gray-100 p-4">
      <FlowButton text="Launch Live SOC" />
    </div>
  )
}

export default function GlassFolderCardsDemo() {
  return (
    <div className="flex flex-col gap-12 p-8">
      <ComponentDemo />
      <FlowButtonDemo />
      <GlassFolder label="Q-LLM Quarantine" art="aurora" seed={3} />
    </div>
  )
}

export { ComponentDemo as DemoOne }
