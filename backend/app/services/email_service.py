import os
from pathlib import Path
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import Dict, Any, List
from dotenv import load_dotenv

load_dotenv()
backend_env = Path(__file__).resolve().parent.parent.parent / ".env"
if backend_env.exists():
    load_dotenv(dotenv_path=backend_env)


class EmailService:
    @staticmethod
    def get_smtp_config() -> Dict[str, Any]:
        return {
            "server": os.getenv("SMTP_SERVER", "smtp.gmail.com"),
            "port": int(os.getenv("SMTP_PORT", "587")),
            "email": os.getenv("SMTP_EMAIL", "").strip(),
            "password": os.getenv("SMTP_PASSWORD", "").strip(),
            "from_name": os.getenv("SMTP_FROM_NAME", "SAHAYAK AI • Scholarship Assistant"),
            "use_tls": os.getenv("SMTP_USE_TLS", "True").lower() in ("true", "1", "yes"),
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
                    <div style="font-size: 13px; color: #334155;">
                        <strong>Required Documents:</strong>
                        <ul style="margin: 6px 0 0 0; padding-left: 16px; list-style-type: none;">
                            {docs_html}
                        </ul>
                    </div>
                </div>
                """
        else:
            scholarships_html = """
            <div style="background: #fef2f2; border: 1px solid #fecaca; border-radius: 8px; padding: 16px; color: #991b1b; text-align: center;">
                <p style="margin: 0; font-weight: 600;">No exact matched scholarships found for this profile.</p>
                <p style="margin: 6px 0 0 0; font-size: 13px; color: #b91c1c;">Please review your profile details or upload updated certificates.</p>
            </div>
            """

        # Roadmap HTML
        roadmap_html = ""
        if roadmap:
            for idx, step in enumerate(roadmap, 1):
                roadmap_html += f"""
                <div style="display: flex; align-items: flex-start; margin-bottom: 12px;">
                    <div style="background: #6366f1; color: #ffffff; width: 24px; height: 24px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: bold; flex-shrink: 0; margin-right: 12px; line-height: 24px; text-align: center;">
                        {idx}
                    </div>
                    <div style="background: #f1f5f9; padding: 10px 14px; border-radius: 6px; flex-grow: 1; font-size: 14px; color: #1e293b; border-left: 3px solid #6366f1;">
                        {step}
                    </div>
                </div>
                """
        else:
            roadmap_html = "<p style='color: #64748b;'>No roadmap steps generated.</p>"

        # Complete Email Template
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>SAHAYAK AI - Scholarship Eligibility Report</title>
        </head>
        <body style="margin: 0; padding: 0; background-color: #0f172a; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; color: #334155;">
            <div style="max-width: 650px; margin: 20px auto; background: #ffffff; border-radius: 12px; overflow: hidden; box-shadow: 0 10px 25px rgba(0,0,0,0.3);">
                
                <!-- Header -->
                <div style="background: linear-gradient(135deg, #1e1b4b 0%, #312e81 50%, #4338ca 100%); padding: 32px 24px; text-align: center; color: #ffffff;">
                    <div style="display: inline-block; background: rgba(255, 255, 255, 0.15); padding: 4px 12px; border-radius: 20px; font-size: 11px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; margin-bottom: 12px;">
                        AI Powered Scholarship Engine
                    </div>
                    <h1 style="margin: 0; font-size: 26px; font-weight: 800; letter-spacing: -0.5px; color: #ffffff;">
                        SAHAYAK AI
                    </h1>
                    <p style="margin: 8px 0 0 0; font-size: 14px; color: #c7d2fe;">
                        Your Personalized Scholarship & Career Roadmap Report
                    </p>
                </div>

                <!-- Intro -->
                <div style="padding: 24px 28px 12px 28px;">
                    <p style="font-size: 16px; margin: 0 0 12px 0; color: #0f172a;">
                        Hello <strong>{student_name}</strong>,
                    </p>
                    <p style="font-size: 14px; line-height: 1.6; color: #475569; margin: 0;">
                        Thank you for using <strong>Sahayak AI</strong>. Our multi-agent AI pipeline has processed your uploaded documents, verified eligibility criteria, and matched you with tailored scholarship opportunities.
                    </p>
                </div>

                <!-- Profile Summary Card -->
                <div style="margin: 12px 28px 24px 28px; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 10px; padding: 18px;">
                    <h3 style="margin: 0 0 12px 0; font-size: 14px; text-transform: uppercase; letter-spacing: 1px; color: #64748b; font-weight: 700;">
                        Student Profile Summary
                    </h3>
                    <table style="width: 100%; border-collapse: collapse; font-size: 13px;">
                        <tr>
                            <td style="padding: 6px 0; color: #64748b; width: 40%;"><strong>Full Name:</strong></td>
                            <td style="padding: 6px 0; color: #0f172a; font-weight: 600;">{student_name}</td>
                        </tr>
                        <tr>
                            <td style="padding: 6px 0; color: #64748b;"><strong>Category:</strong></td>
                            <td style="padding: 6px 0; color: #0f172a; font-weight: 600;">{category}</td>
                        </tr>
                        <tr>
                            <td style="padding: 6px 0; color: #64748b;"><strong>Domicile State:</strong></td>
                            <td style="padding: 6px 0; color: #0f172a; font-weight: 600;">{domicile}</td>
                        </tr>
                        <tr>
                            <td style="padding: 6px 0; color: #64748b;"><strong>Annual Family Income:</strong></td>
                            <td style="padding: 6px 0; color: #0f172a; font-weight: 600;">{income_str}</td>
                        </tr>
                        <tr>
                            <td style="padding: 6px 0; color: #64748b;"><strong>Institution / College:</strong></td>
                            <td style="padding: 6px 0; color: #0f172a; font-weight: 600;">{college}</td>
                        </tr>
                        <tr>
                            <td style="padding: 6px 0; color: #64748b;"><strong>Course / Branch:</strong></td>
                            <td style="padding: 6px 0; color: #0f172a; font-weight: 600;">{course}</td>
                        </tr>
                    </table>
                </div>

                <!-- Matched Scholarships -->
                <div style="padding: 0 28px 20px 28px;">
                    <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 14px; border-bottom: 2px solid #f1f5f9; padding-bottom: 8px;">
                        <h2 style="margin: 0; font-size: 18px; color: #0f172a; font-weight: 700;">
                            🎯 Matched Scholarships ({len(scholarships)})
                        </h2>
                    </div>
                    {scholarships_html}
                </div>

                <!-- Action Plan Roadmap -->
                <div style="padding: 0 28px 24px 28px;">
                    <div style="margin-bottom: 14px; border-bottom: 2px solid #f1f5f9; padding-bottom: 8px;">
                        <h2 style="margin: 0; font-size: 18px; color: #0f172a; font-weight: 700;">
                            🗺️ Application Action Plan Roadmap
                        </h2>
                    </div>
                    {roadmap_html}
                </div>

                <!-- Footer -->
                <div style="background: #f8fafc; border-top: 1px solid #e2e8f0; padding: 20px 28px; text-align: center;">
                    <p style="margin: 0 0 6px 0; font-size: 12px; color: #64748b;">
                        Generated automatically by <strong>Sahayak AI</strong> • Empowering Education Through AI
                    </p>
                    <p style="margin: 0; font-size: 11px; color: #94a3b8;">
                        This is an automated advisory report. Please verify deadlines and official state/central portals before final submission.
                    </p>
                </div>

            </div>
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
        text = f"=== SAHAYAK AI SCHOLARSHIP REPORT ===\n\n"
        text += f"Student: {student_name}\n"
        text += f"Category: {profile.get('category', 'N/A')}\n"
        text += f"State: {profile.get('domicile_state', 'N/A')}\n"
        text += f"Annual Income: {profile.get('annual_income', 'N/A')}\n\n"
        text += f"--- MATCHED SCHOLARSHIPS ({len(scholarships)}) ---\n"
        for s in scholarships:
            text += f"* {s.get('name')}: Max Income {s.get('max_income')}, State: {s.get('state')}\n"
            text += f"  Required Documents: {', '.join(s.get('required_documents', []))}\n\n"
        text += f"--- ACTION ROADMAP ---\n"
        for i, step in enumerate(roadmap, 1):
            text += f"{i}. {step}\n"
        return text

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

        # Check if SMTP credentials are provided
        if not config["email"] or not config["password"]:
            print(f"[EmailService] SMTP credentials not set. Simulated email dispatched to: {target_email}")
            return {
                "sent": False,
                "simulated": True,
                "recipient": target_email,
                "message": f"Report prepared for {target_email}. Configure SMTP_EMAIL and SMTP_PASSWORD in backend/.env for live delivery."
            }

        try:
            msg = MIMEMultipart("alternative")
            msg["Subject"] = f"🎓 Your Sahayak AI Scholarship Report & Roadmap - {student_name}"
            msg["From"] = f"{config['from_name']} <{config['email']}>"
            msg["To"] = target_email

            part1 = MIMEText(text_content, "plain", "utf-8")
            part2 = MIMEText(html_content, "html", "utf-8")
            msg.attach(part1)
            msg.attach(part2)

            print(f"[EmailService] Connecting to SMTP server {config['server']}:{config['port']}...")
            
            if config["port"] == 465:
                # SSL
                with smtplib.SMTP_SSL(config["server"], config["port"], timeout=20) as server:
                    server.login(config["email"], config["password"])
                    server.sendmail(config["email"], [target_email], msg.as_string())
            else:
                # STARTTLS (e.g. port 587)
                with smtplib.SMTP(config["server"], config["port"], timeout=20) as server:
                    if config["use_tls"]:
                        server.starttls()
                    server.login(config["email"], config["password"])
                    server.sendmail(config["email"], [target_email], msg.as_string())

            print(f"[EmailService] Email successfully delivered to {target_email}")
            return {
                "sent": True,
                "simulated": False,
                "recipient": target_email,
                "message": f"Scholarship report sent successfully to {target_email} via SMTP."
            }

        except Exception as e:
            error_msg = str(e)
            print(f"[EmailService] SMTP Error: {error_msg}")
            return {
                "sent": False,
                "simulated": False,
                "recipient": target_email,
                "error": error_msg,
                "message": f"SMTP Error while delivering report: {error_msg}"
            }
