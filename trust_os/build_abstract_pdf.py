"""
build_abstract_pdf.py
======================
Generates an IEEE/College-Style, Publication-Ready PDF Abstract & Proposal:
"TrustOS: An On-Device AI Guardian for Everyday Smartphone Security and Psychological Scam Mitigation"
Candidate: Md Ibrahim (Reg No: CU23BCA0035A)
Course Faculty & Guide: Prof. Anuradha
Submitted To: Dr. Bharath
100% Free & Open-Source, Zero-Cost Architecture (Ollama / Local Sandbox)
"""

import os
import sys

PDF_FILENAME = "Md_Ibrahim_TrustOS_Project_Abstract.pdf"
OUTPUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), PDF_FILENAME)


def generate_with_reportlab():
    from reportlab.lib.pagesizes import letter
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
    )

    doc = SimpleDocTemplate(
        OUTPUT_PATH,
        pagesize=letter,
        rightMargin=34,
        leftMargin=34,
        topMargin=26,
        bottomMargin=26,
    )

    styles = getSampleStyleSheet()

    navy = colors.HexColor("#0F172A")
    primary_blue = colors.HexColor("#1E40AF")
    teal_accent = colors.HexColor("#0D9488")
    dark_gray = colors.HexColor("#334155")
    light_bg = colors.HexColor("#F8FAFC")
    border_color = colors.HexColor("#CBD5E1")

    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=14,
        alignment=1,
        spaceAfter=2,
    )

        "DocSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.8,
        leading=11.5,
        textColor=primary_blue,
        alignment=1,

    meta_box_style = ParagraphStyle(
        "MetaBoxText",
        parent=styles["Normal"],
        fontSize=7.8,
        leading=10.5,
        textColor=navy,
        alignment=1,
    )

    h1_style = ParagraphStyle(
        "SectionH1",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=8.8,
        leading=11.5,
        textColor=navy,
        spaceBefore=4,
        spaceAfter=1.5,
    )

        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.5,
        spaceAfter=2.5,
    )

    callout_style = ParagraphStyle(
        "Callout",
        parent=styles["Normal"],
        fontName="Helvetica-Oblique",
        fontSize=7.2,
    )

    bullet_style = ParagraphStyle(
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.2,
        leading=9.8,
        textColor=dark_gray,
        leftIndent=10,
        firstLineIndent=-6,

    story = []

    # Title & Subtitle
    story.append(Paragraph("TrustOS: An On-Device AI Guardian for Everyday Smartphone Security and Psychological Scam Mitigation", title_style))
    story.append(Paragraph("Zero-Permission Architecture: Combating Panic Scams via Android Notification Interception & Cognitive Defense", subtitle_style))

    # Metadata Box
    meta_html = (
    )
    meta_table = Table([[Paragraph(meta_html, meta_box_style)]], colWidths=[544])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), light_bg),
        ('BOX', (0, 0), (-1, -1), 0.75, primary_blue),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 3))

    # Abstract Callout Box
    abstract_text = (
        "fake electricity disconnections, courier fraud, exposed OTPs, and impulsive UPI transfers under call pressure. However, real-world deployment "
        "normally stalls because <b>commercial banks strictly forbid third-party API integration</b>, and <b>Gmail requires costly audits</b>. "
        "This project presents <b>TrustOS (CognitiveShield)</b>: an on-device AI guardian featuring a <b>Zero-API, Non-Invasive Architecture</b>. "
        "Instead of requesting restricted banking or Gmail permissions, TrustOS leverages Android's official <b>NotificationListenerService</b> to "
        "intercept incoming notification banners across SMS and apps, pairing this with a <b>SYSTEM_ALERT_WINDOW</b> floating overlay and <b>upi://pay</b> "
        "intent verification. Operating via a <b>Screening Agent</b> (extracting psychological manipulation cues) and a <b>Mindful Guardian</b> "
        "(triggering a 10s Cognitive Cool-Down reflection timer), TrustOS achieves complete platform feasibility with zero cloud fees ($0.00)."
    )
    box_data = [[Paragraph(abstract_text, callout_style)]]
    box_table = Table(box_data, colWidths=[544])
    box_table.setStyle(TableStyle([
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    story.append(box_table)
    story.append(Spacer(1, 2.5))

    # Section 1: Solving the Permission Bottleneck
    # Section 2: 5 Mind-Blowing Psychological Features
    story.append(Paragraph("2. Five Mind-Blowing Psychological Defense Features", h1_style))
    features = [
        ("The 'Cognitive Cool-Down' & Panic Interrupter", "When extreme urgency is detected, displays a calming blue screen with a 10s reflection timer: 'Take a breath. Genuine electricity boards never disconnect power via SMS without 15-day official notice.' Breaks panic before rash payments."),
        ("Linguistic Manipulation X-Ray Heatmap", "Visually dissects the scammer's psychological playbook: highlights Artificial Urgency (92% Stress Score), Fake Authority (impersonating officials), and Financial Traps in clear colors."),
        ("The 'Biometric Mirror' & UPI Deep-Link Friction", "Intercepts upi://pay links when users are on calls, prompting: 'Did someone on the phone tell you to send money to receive a refund?' Confirms if the scenario matches known refund scams."),
        ("Secure OTP Vault with 60-Second Self-Destruct Mask", "Completely redacts OTPs from notification drop-downs to prevent shoulder surfing or malware scraping; provides a 1-tap copy button that securely self-destructs after 60 seconds."),
        ("Family Shield & Senior Citizen Angel Guardian", "Dispatches a silent, non-intrusive reassurance notice to a designated family member when an elder receives high-risk extortion or digital arrest threats: 'Father received a power cutoff scam SMS. Action was safely defused.'")
    ]
    for title, desc in features:
        story.append(Paragraph(f"• <b>{title}</b>: {desc}", bullet_style))

    story.append(Spacer(1, 2))

        "If Scam: Cognitive Cool-Down & X-Ray Heatmap &rarr; If UPI: Biometric Mirror checks intent &rarr; Silent Family Reassurance Notice. "
        "Runs 100% locally on standard student hardware using lightweight models (Ollama / Llama-3.2) with zero cloud fees ($0.00)."
    )
    story.append(Paragraph(p_arch, body_style))

    # Section 4: Roadmap Table
    table_data = [
        ["Phase", "Milestone", "Core Deliverables (100% Free)", "Evaluation Criteria"],
        ["Phase 3", "Cognitive Cool-Down UI", "Calming screen with 10s reflection timer & X-Ray heatmap", "Successfully de-escalates panic"],
        ["Phase 4", "UPI Intent & Family Shield", "upi://pay intent interceptor & silent family reassurance ping", "Prevents unverified transfers"],
        ["Phase 5", "Evaluation & Final Viva", "Test bench with 50+ real scam cases, thesis documentation", "Ready for degree viva"],
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), navy),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 7.2),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 2),
        ('TOPPADDING', (0, 0), (-1, 0), 2),
        ('GRID', (0, 0), (-1, -1), 0.5, border_color),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 6.8),
        ('TOPPADDING', (0, 1), (-1, -1), 1.8),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 1.8),
    story.append(t)

    doc.build(story)
    print(f"[+] Successfully generated Zero-API Project PDF at: {OUTPUT_PATH}")


def generate_fallback_pdf():
        "TRUSTOS: AN ON-DEVICE AI GUARDIAN FOR DAILY SMARTPHONE SECURITY & SCAM MITIGATION",
        "Final Year Degree Research Abstract & Capstone Proposal | 100% Free & Open-Source Stack",
        "Candidate: Md Ibrahim (CU23BCA0035A) | Guide: Prof. Anuradha | Submitted To: Dr. Bharath",
        "Zero-Permission Architecture: Bypassing Bank/Gmail API Limits via Notification Interception",
        "--------------------------------------------------------------------------------",
        "Everyday smartphone users face severe financial loss from psychological social engineering:",
        "fake electricity disconnections, courier fraud, exposed OTPs, and impulsive UPI transfers under",
        "call pressure. However, real-world deployment normally stalls because commercial banks strictly",
        "forbid third-party API integration, and Gmail requires costly enterprise security audits.",
        "This project presents TrustOS (CognitiveShield): an on-device AI guardian featuring a Zero-API,",
        "Non-Invasive Architecture. Instead of requesting restricted banking or Gmail permissions, TrustOS",
        "leverages Android's official NotificationListenerService to intercept incoming notification banners",
        "across SMS and apps, pairing this with a SYSTEM_ALERT_WINDOW floating overlay and upi://pay",
        "intent verification. Operating via a Screening Agent (extracting psychological manipulation cues)",
        "and a Mindful Guardian (triggering a 10s Cognitive Cool-Down reflection timer), TrustOS achieves",
        "- No Banking API Required: Inspects upi://pay payment intents before banking apps open.",
        "- No Risky READ_SMS Permission: Captures notification text natively without Play Store flags.",
        "- Floating Cognitive Cool-Down: Uses SYSTEM_ALERT_WINDOW to show calming reflection overlays.",
        "",
        "3. FIVE MIND-BLOWING PSYCHOLOGICAL DEFENSE FEATURES",
        "1. Cognitive Cool-Down & Panic Interrupter: 10s calming reflection timer breaks panic.",
        "2. Linguistic Manipulation X-Ray Heatmap: Dissects artificial urgency, authority, and traps.",
        "3. Biometric Mirror & UPI Deep-Link Friction: Questions user intent before unverified UPI transfers.",
        "4. Secure OTP Vault with 60s Self-Destruct Mask: Automatically hides OTPs from notification previews.",
        "5. Family Shield Reassurance Network: Silently alerts designated family when elders are targeted.",
        "",
        "4. SYSTEM WORKFLOW & 100% FREE LOCAL ARCHITECTURE",
        "",
        "5. 12-WEEK IMPLEMENTATION ROADMAP & DELIVERABLES",
        "- Weeks 1-3: NotificationListenerService implementation capturing SMS and WhatsApp alerts.",
        "- Weeks 4-6: NLP urgency classifier detecting panic, fear, and authority cues in notifications.",
        "- Weeks 7-9: Calming intervention screen with 10s reflection timer and manipulation heatmap.",
        "- Week 12: Benchmark evaluation with 50+ real scam cases, thesis documentation, and viva prep.",
        "",
        "psychological manipulation, panic scams, and financial loss with complete privacy and zero cost."
    ]

    objects = []
    objects.append("<< /Type /Catalog /Pages 2 0 R >>")
    objects.append("<< /Type /Pages /Kids [3 0 R] /Count 1 >>")

    content_lines = ["BT"]
    content_lines.append("/F2 11 Tf")
    content_lines.append("34 745 Td")
    content_lines.append(f"({lines[0]}) Tj")
    
    content_lines.append("/F1 8.5 Tf")
    content_lines.append("0 -13 Td")
    
    content_lines.append("/F2 8.5 Tf")
    content_lines.append("0 -11 Td")
    content_lines.append(f"({lines[2]}) Tj")
            content_lines.append("0 -14 Td")
            content_lines.append(f"({escaped}) Tj")
            content_lines.append("/F1 8 Tf")
        elif line.startswith("   ") or line.startswith("- "):
            content_lines.append("0 -10.5 Td")
            content_lines.append(f"({escaped}) Tj")
        elif line == "":
            content_lines.append("0 -4.5 Td")
        else:
            content_lines.append("0 -11 Td")
            content_lines.append(f"({escaped}) Tj")
            

    pdf_parts = ["%PDF-1.4\n"]
    xref = [0]
    offset = len(pdf_parts[0])

    for i, obj in enumerate(objects, 1):
        xref.append(offset)
        chunk = f"{i} 0 obj\n{obj}\nendobj\n"
        pdf_parts.append(chunk)

    xref_offset = offset
    pdf_parts.append(f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n")
    for pos in xref[1:]:
        pdf_parts.append(f"{pos:010d} 00000 n \n")
    pdf_parts.append(f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref_offset}\n%%EOF\n")

    with open(OUTPUT_PATH, "wb") as f:
        f.write("".join(pdf_parts).encode("latin-1"))
    print(f"[+] Fallback PDF written to: {OUTPUT_PATH}")
        import reportlab
        generate_with_reportlab()
    except Exception as e:
        generate_fallback_pdf()


if __name__ == "__main__":
    main()
