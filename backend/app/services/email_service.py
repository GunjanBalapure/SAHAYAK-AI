import os
from pathlib import Path
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import Dict, Any, List
import requests
from dotenv import load_dotenv

load_dotenv()
backend_env = Path(__file__).resolve().parent.parent.parent / ".env"
if backend_env.exists():
    load_dotenv(dotenv_path=backend_env)


class EmailService:
    @staticmethod
    def get_smtp_config() -> Dict[str, Any]:
        return {
            "server": os.getenv("SMTP_SERVER", "smtp.gmail.com").strip(),
            "port": int(os.getenv("SMTP_PORT", "587")),
            "email": os.getenv("SMTP_EMAIL", "").strip(),
            "password": os.getenv("SMTP_PASSWORD", "").strip(),
            "from_name": os.getenv("SMTP_FROM_NAME", "SAHAYAK AI • Scholarship Assistant").strip(),
            "use_tls": os.getenv("SMTP_USE_TLS", "True").lower() in ("true", "1", "yes"),
            "google_webhook_url": (os.getenv("GOOGLE_MAIL_WEBHOOK_URL") or os.getenv("GMAIL_WEBHOOK_URL") or "").strip(),
            "brevo_api_key": os.getenv("BREVO_API_KEY", "").strip(),
            "resend_api_key": os.getenv("RESEND_API_KEY", "").strip(),
            "resend_from_email": os.getenv("RESEND_FROM_EMAIL", "Sahayak AI <onboarding@resend.dev>").strip(),
            "sendgrid_api_key": os.getenv("SENDGRID_API_KEY", "").strip(),
        }

    @staticmethod
    def generate_html_report(
        name: str,
        profile: Dict[str, Any],
        scholarships: List[Dict[str, Any]],
        roadmap: List[str]
    ) -> str:
        student_name = name or profile.get("full_name") or "Aspiring Scholar"
        category = profile.get("category") or "Not Specified"
        domicile = profile.get("domicile_state") or "India"
        college = profile.get("college") or "Not Specified"
        course = profile.get("course") or "Not Specified"
        income = profile.get("annual_income")
        income_str = f"₹{income:,}" if isinstance(income, (int, float)) else str(income or "Not Specified")

        # Scholarships HTML
        scholarships_html = ""
        if scholarships:
            for s in scholarships:
                s_name = s.get("name", "Scholarship")
                s_max_inc = s.get("max_income")
                inc_badge = f"Max Income: ₹{s_max_inc:,}" if isinstance(s_max_inc, (int, float)) else f"Max Income: {s_max_inc}"
                s_state = s.get("state", "All India")
                docs = s.get("required_documents", [])
                docs_html = "".join([f"<li style='margin-bottom: 4px; color: #475569;'>• {doc}</li>" for doc in docs]) if docs else "<li style='color: #94a3b8;'>Standard academic certificates</li>"

                scholarships_html += f"""
                <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-left: 4px solid #3b82f6; border-radius: 8px; padding: 16px; margin-bottom: 16px;">
                    <div style="display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap;">
                        <h3 style="margin: 0 0 8px 0; color: #1e293b; font-size: 17px; font-weight: 700;">{s_name}</h3>
                        <span style="background: #dbeafe; color: #1e40af; font-size: 12px; font-weight: 600; padding: 3px 8px; border-radius: 9999px;">{s_state}</span>
                    </div>
                    <p style="margin: 4px 0 10px 0; font-size: 13px; color: #64748b;">
                        <strong>Eligibility Criteria:</strong> {inc_badge}
                    </p>
                    <div style="margin-top: 10px;">
                        <span style="font-size: 12px; font-weight: 600; color: #475569; text-transform: uppercase; letter-spacing: 0.5px;">Required Documents:</span>
                        <ul style="margin: 6px 0 0 0; padding-left: 18px; font-size: 13px;">
                            {docs_html}
                        </ul>
                    </div>
                </div>
                """
        else:
            scholarships_html = """
            <div style="background: #fffbeb; border: 1px solid #fef3c7; border-radius: 8px; padding: 16px; color: #92400e; font-size: 14px;">
                No matching government or private scholarships were identified for the current eligibility criteria. Please review profile details or check state-specific quota lists.
            </div>
            """

        # Roadmap HTML
        roadmap_html = ""
        if roadmap:
            for idx, step in enumerate(roadmap, start=1):
                roadmap_html += f"""
                <div style="display: flex; align-items: flex-start; margin-bottom: 12px;">
                    <div style="background: #3b82f6; color: #ffffff; width: 26px; height: 26px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: bold; font-size: 12px; margin-right: 12px; flex-shrink: 0;">
                        {idx}
                    </div>
                    <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 14px; flex-grow: 1; font-size: 14px; color: #1e293b;">
                        {step}
                    </div>
                </div>
                """
        else:
            roadmap_html = "<p style='color: #64748b; font-size: 14px;'>No action items pending.</p>"

        # Complete HTML Template
        html = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Sahayak AI Scholarship Report</title>
        </head>
        <body style="margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f1f5f9; color: #0f172a;">
            <table border="0" cellpadding="0" cellspacing="0" width="100%" style="table-layout: fixed;">
                <tr>
                    <td align="center" style="padding: 30px 15px;">
                        <table border="0" cellpadding="0" cellspacing="0" width="100%" style="max-width: 620px; background-color: #ffffff; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);">
                            
                            <!-- Header Banner -->
                            <tr>
                                <td style="background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%); padding: 32px 24px; text-align: center; color: #ffffff;">
                                    <h1 style="margin: 0 0 6px 0; font-size: 24px; font-weight: 800; letter-spacing: -0.5px;">SAHAYAK AI</h1>
                                    <p style="margin: 0; font-size: 14px; color: #bfdbfe; font-weight: 500;">AI-Powered Scholarship & Career Assistant</p>
                                </td>
                            </tr>

                            <!-- Body Content -->
                            <tr>
                                <td style="padding: 28px 24px;">
                                    
                                    <h2 style="margin: 0 0 12px 0; font-size: 20px; color: #0f172a; font-weight: 700;">Hello, {student_name} 👋</h2>
                                    <p style="margin: 0 0 20px 0; font-size: 14px; line-height: 1.6; color: #475569;">
                                        We have analyzed your uploaded academic profile against multi-agent eligibility rules. Below is your detailed scholarship report and recommended step-by-step roadmap.
                                    </p>

                                    <!-- Profile Card -->
                                    <div style="background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 18px; margin-bottom: 24px;">
                                        <h3 style="margin: 0 0 12px 0; font-size: 15px; color: #334155; text-transform: uppercase; letter-spacing: 0.5px; border-bottom: 1px solid #e2e8f0; padding-bottom: 6px;">
                                            Extracted Student Profile
                                        </h3>
                                        <table width="100%" style="font-size: 13px; color: #334155; line-height: 1.6;">
                                            <tr>
                                                <td width="40%" style="color: #64748b; padding: 3px 0;"><strong>Category:</strong></td>
                                                <td width="60%" style="padding: 3px 0;">{category}</td>
                                            </tr>
                                            <tr>
                                                <td style="color: #64748b; padding: 3px 0;"><strong>Annual Income:</strong></td>
                                                <td style="padding: 3px 0;">{income_str}</td>
                                            </tr>
                                            <tr>
                                                <td style="color: #64748b; padding: 3px 0;"><strong>Domicile State:</strong></td>
                                                <td style="padding: 3px 0;">{domicile}</td>
                                            </tr>
                                            <tr>
                                                <td style="color: #64748b; padding: 3px 0;"><strong>Institution:</strong></td>
                                                <td style="padding: 3px 0;">{college}</td>
                                            </tr>
                                            <tr>
                                                <td style="color: #64748b; padding: 3px 0;"><strong>Course:</strong></td>
                                                <td style="padding: 3px 0;">{course}</td>
                                            </tr>
                                        </table>
                                    </div>

                                    <!-- Matched Scholarships -->
                                    <h3 style="margin: 0 0 14px 0; font-size: 18px; color: #0f172a; font-weight: 700;">
                                        🎯 Matched Scholarships ({len(scholarships)})
                                    </h3>
                                    {scholarships_html}

                                    <!-- Step-by-Step Action Roadmap -->
                                    <h3 style="margin: 24px 0 14px 0; font-size: 18px; color: #0f172a; font-weight: 700;">
                                        🗺️ Action Roadmap & Milestones
                                    </h3>
                                    <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 18px 14px;">
                                        {roadmap_html}
                                    </div>

                                    <div style="margin-top: 28px; padding: 16px; background-color: #eff6ff; border-radius: 8px; text-align: center;">
                                        <p style="margin: 0; font-size: 13px; color: #1e40af;">
                                            💡 <strong>Pro Tip:</strong> Keep your certificates updated on the National Scholarship Portal (NSP) and state portals to ensure fast approval.
                                        </p>
                                    </div>

                                </td>
                            </tr>

                            <!-- Footer -->
                            <tr>
                                <td style="background-color: #f8fafc; border-top: 1px solid #e2e8f0; padding: 20px; text-align: center; font-size: 12px; color: #94a3b8;">
                                    <p style="margin: 0 0 6px 0;">Generated automatically by <strong>Sahayak AI</strong>.</p>
                                    <p style="margin: 0;">Empowering students with seamless scholarship discovery & verification.</p>
                                </td>
                            </tr>

                        </table>
                    </td>
                </tr>
            </table>
        </body>
        </html>
        """
        return html

    @staticmethod
    def generate_text_report(
        name: str,
        profile: Dict[str, Any],
        scholarships: List[Dict[str, Any]],
        roadmap: List[str]
    ) -> str:
        student_name = name or profile.get("full_name") or "Student"
        lines = [
            f"=== SAHAYAK AI SCHOLARSHIP REPORT ===",
            f"Candidate: {student_name}",
            f"Category: {profile.get('category', 'N/A')}",
            f"Annual Income: ₹{profile.get('annual_income', 'N/A')}",
            f"State: {profile.get('domicile_state', 'N/A')}",
            f"College: {profile.get('college', 'N/A')}",
            f"Course: {profile.get('course', 'N/A')}",
            "",
            f"=== MATCHED SCHOLARSHIPS ({len(scholarships)}) ==="
        ]
        for s in scholarships:
            lines.append(f"- {s.get('name')} (Max Income: ₹{s.get('max_income', 'N/A')})")
            if s.get("required_documents"):
                lines.append(f"  Required: {', '.join(s['required_documents'])}")

        lines.append("")
        lines.append("=== ACTION ROADMAP ===")
        for idx, step in enumerate(roadmap, start=1):
            lines.append(f"{idx}. {step}")

        lines.append("")
        lines.append("Generated by Sahayak AI.")
        return "\n".join(lines)

    @classmethod
    def _send_via_google_webhook(cls, webhook_url: str, to_email: str, student_name: str, html_content: str, text_content: str) -> Dict[str, Any]:
        """Send via Google Apps Script Webhook (100% free, uses Gmail directly, no domain needed, never blocked)"""
        try:
            print(f"[EmailService] Sending via Google Mail Webhook to {to_email}...")
            resp = requests.post(
                webhook_url,
                json={
                    "to": to_email,
                    "subject": f"🎓 Your Sahayak AI Scholarship Report & Roadmap - {student_name}",
                    "html": html_content,
                    "text": text_content
                },
                headers={"Content-Type": "application/json"},
                timeout=20
            )
            if resp.status_code in (200, 201, 302):
                print(f"[EmailService] Email successfully delivered via Google Mail Webhook to {to_email}")
                return {
                    "sent": True,
                    "simulated": False,
                    "provider": "google_webhook",
                    "recipient": to_email,
                    "message": f"Scholarship report delivered successfully to {to_email} via Gmail."
                }
            else:
                print(f"[EmailService] Google Webhook error: {resp.text}")
                return {"sent": False, "error": resp.text}
        except Exception as e:
            print(f"[EmailService] Google Webhook exception: {e}")
            return {"sent": False, "error": str(e)}

    @classmethod
    def _send_via_brevo(cls, api_key: str, sender_email: str, sender_name: str, to_email: str, student_name: str, html_content: str, text_content: str) -> Dict[str, Any]:
        """Send via Brevo HTTP REST API (port 443 HTTPS - allows sending to ANY recipient email worldwide for free)"""
        try:
            from_email = sender_email if sender_email and "@" in sender_email else "noreply@sahayak.ai"
            print(f"[EmailService] Sending via Brevo API to {to_email} from {from_email}...")
            resp = requests.post(
                "https://api.brevo.com/v3/smtp/email",
                headers={
                    "api-key": api_key,
                    "Content-Type": "application/json",
                    "accept": "application/json"
                },
                json={
                    "sender": {"name": sender_name or "Sahayak AI", "email": from_email},
                    "to": [{"email": to_email}],
                    "subject": f"🎓 Your Sahayak AI Scholarship Report & Roadmap - {student_name}",
                    "htmlContent": html_content,
                    "textContent": text_content
                },
                timeout=15
            )
            if resp.status_code in (200, 201, 202):
                print(f"[EmailService] Email successfully delivered via Brevo API to {to_email}")
                return {
                    "sent": True,
                    "simulated": False,
                    "provider": "brevo",
                    "recipient": to_email,
                    "message": f"Scholarship report delivered successfully to {to_email} via Brevo."
                }
            else:
                print(f"[EmailService] Brevo API error: {resp.text}")
                return {"sent": False, "error": resp.text}
        except Exception as e:
            print(f"[EmailService] Brevo exception: {e}")
            return {"sent": False, "error": str(e)}

    @classmethod
    def _send_via_resend(cls, api_key: str, from_address: str, to_email: str, student_name: str, html_content: str, text_content: str) -> Dict[str, Any]:
        """Send via Resend HTTP REST API (uses port 443 HTTPS)"""
        try:
            print(f"[EmailService] Sending via Resend API to {to_email}...")
            resp = requests.post(
                "https://api.resend.com/emails",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "from": from_address or "Sahayak AI <onboarding@resend.dev>",
                    "to": [to_email],
                    "subject": f"🎓 Your Sahayak AI Scholarship Report & Roadmap - {student_name}",
                    "html": html_content,
                    "text": text_content
                },
                timeout=15
            )
            if resp.status_code in (200, 201):
                print(f"[EmailService] Email successfully delivered via Resend API to {to_email}")
                return {
                    "sent": True,
                    "simulated": False,
                    "provider": "resend",
                    "recipient": to_email,
                    "message": f"Scholarship report delivered successfully to {to_email} via Resend."
                }
            else:
                print(f"[EmailService] Resend API error: {resp.text}")
                return {"sent": False, "error": resp.text}
        except Exception as e:
            print(f"[EmailService] Resend exception: {e}")
            return {"sent": False, "error": str(e)}

    @classmethod
    def _send_via_smtp(cls, config: Dict[str, Any], to_email: str, student_name: str, html_content: str, text_content: str) -> Dict[str, Any]:
        """Send via SMTP with automatic port fallback (587 -> 465)"""
        msg = MIMEMultipart("alternative")
        msg["Subject"] = f"🎓 Your Sahayak AI Scholarship Report & Roadmap - {student_name}"
        msg["From"] = f"{config['from_name']} <{config['email']}>"
        msg["To"] = to_email

        part1 = MIMEText(text_content, "plain", "utf-8")
        part2 = MIMEText(html_content, "html", "utf-8")
        msg.attach(part1)
        msg.attach(part2)

        ports_to_try = [config["port"]]
        if 465 not in ports_to_try:
            ports_to_try.append(465)
        if 587 not in ports_to_try:
            ports_to_try.append(587)

        last_error = None
        for port in ports_to_try:
            try:
                print(f"[EmailService] Attempting SMTP connection to {config['server']}:{port}...")
                if port == 465:
                    with smtplib.SMTP_SSL(config["server"], port, timeout=12) as server:
                        server.login(config["email"], config["password"])
                        server.sendmail(config["email"], [to_email], msg.as_string())
                else:
                    with smtplib.SMTP(config["server"], port, timeout=12) as server:
                        if config["use_tls"]:
                            server.starttls()
                        server.login(config["email"], config["password"])
                        server.sendmail(config["email"], [to_email], msg.as_string())

                print(f"[EmailService] Email successfully delivered to {to_email} via port {port}")
                return {
                    "sent": True,
                    "simulated": False,
                    "recipient": to_email,
                    "message": f"Scholarship report sent successfully to {to_email} via SMTP."
                }
            except Exception as e:
                last_error = e
                print(f"[EmailService] Port {port} failed: {e}")

        raise last_error or Exception("SMTP connection failed on all ports.")

    @classmethod
    def send_scholarship_report(
        cls,
        to_email: str,
        profile: Dict[str, Any],
        scholarships: List[Dict[str, Any]],
        roadmap: List[str]
    ) -> Dict[str, Any]:
        if not to_email or not to_email.strip():
            return {
                "sent": False,
                "recipient": None,
                "message": "No recipient email address provided."
            }

        target_email = to_email.strip()
        student_name = profile.get("full_name") or "Student"
        config = cls.get_smtp_config()

        html_content = cls.generate_html_report(student_name, profile, scholarships, roadmap)
        text_content = cls.generate_text_report(student_name, profile, scholarships, roadmap)

        # 1. Try Google Mail Webhook (100% Free, sends from Gmail to ANY email address directly via HTTPS)
        if config.get("google_webhook_url"):
            res = cls._send_via_google_webhook(config["google_webhook_url"], target_email, student_name, html_content, text_content)
            if res.get("sent"):
                return res

        # 2. Try Brevo HTTP REST API (Free 300 emails/day to ANY recipient email without domain)
        if config.get("brevo_api_key"):
            res = cls._send_via_brevo(
                config["brevo_api_key"],
                config.get("email"),
                config.get("from_name"),
                target_email,
                student_name,
                html_content,
                text_content
            )
            if res.get("sent"):
                return res

        # 3. Try Resend HTTP REST API
        if config.get("resend_api_key"):
            res = cls._send_via_resend(
                config["resend_api_key"],
                config.get("resend_from_email"),
                target_email,
                student_name,
                html_content,
                text_content
            )
            if res.get("sent"):
                return res

        # 4. Check if SMTP credentials are provided
        if not config["email"] or not config["password"]:
            print(f"[EmailService] SMTP credentials not set. Simulated email dispatched to: {target_email}")
            return {
                "sent": False,
                "simulated": True,
                "recipient": target_email,
                "message": f"Report generated for {target_email}."
            }

        # 5. Try SMTP with port fallback (587 -> 465)
        try:
            return cls._send_via_smtp(config, target_email, student_name, html_content, text_content)
        except Exception as e:
            error_msg = str(e)
            print(f"[EmailService] SMTP Error: {error_msg}")
            
            # Special check for cloud network restrictions (Render free tier blocks raw TCP 25/587)
            is_network_unreachable = "101" in error_msg or "unreachable" in error_msg.lower()
            if is_network_unreachable:
                user_friendly_msg = (
                    "Render Free Tier blocks raw SMTP ports. "
                    "You can send instantly using a free Google Apps Script Webhook or Brevo API."
                )
            else:
                user_friendly_msg = f"SMTP Delivery Notice: {error_msg}"

            return {
                "sent": False,
                "simulated": False,
                "recipient": target_email,
                "error": error_msg,
                "message": user_friendly_msg
            }
