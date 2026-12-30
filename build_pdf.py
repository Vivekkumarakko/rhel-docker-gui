from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent
STEPS = [
    ("Pull Firefox", "docker pull jlesage/firefox", "01-pull-firefox.png"),
    ("Start the GUI", "docker run -d --name lab-firefox -p 127.0.0.1:5800:5800 jlesage/firefox", "02-start-gui.png"),
    ("Check the container", "docker ps", "03-running-container.png"),
    ("Open the GUI", "Open http://127.0.0.1:5800 in the RHEL browser", "04-firefox-web-gui.png"),
]


def build():
    w, h = A4
    pdf = canvas.Canvas(str(ROOT / "RHEL-Docker-GUI-Walkthrough.pdf"), pagesize=A4)
    pdf.setTitle("Graphical Firefox in Docker on RHEL")
    pdf.setFillColor(colors.HexColor("#17324d"))
    pdf.rect(0, h - 12, w, 12, fill=1, stroke=0)
    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawString(36, h - 43, "RHEL / DOCKER LAB")
    pdf.setFont("Helvetica-Bold", 24)
    pdf.drawString(36, h - 85, "GUI containers: the concept")
    lines = [
        "Containers normally run without a physical display. GUI applications still",
        "need a display server to draw their windows.",
        "",
        "This image supplies a virtual desktop and a web interface. The interface",
        "streams the desktop to your browser and sends keyboard and mouse input back.",
        "",
        "Docker maps RHEL localhost port 5800 to port 5800 in the container.",
        "The Firefox window inside the page runs in the container; the outer",
        "browser runs on RHEL.",
        "",
        "Unlike X11 or Wayland socket forwarding, this approach does not require",
        "direct access to the host display. Keep the web interface local unless",
        "you have configured secure access.",
    ]
    pdf.setFont("Helvetica", 12)
    for line_no, line in enumerate(lines):
        pdf.drawString(36, h - 130 - line_no * 19, line)
    pdf.setFont("Helvetica", 10)
    pdf.drawString(36, 25, "Graphical Firefox in Docker")
    pdf.drawRightString(w - 36, 25, f"1 / {len(STEPS) + 1}")
    pdf.showPage()
    for i, (title, command, screenshot) in enumerate(STEPS, 1):
        pdf.setFillColor(colors.HexColor("#17324d"))
        pdf.rect(0, h - 12, w, 12, fill=1, stroke=0)
        pdf.setFont("Helvetica-Bold", 11)
        pdf.drawString(36, h - 43, "RHEL / DOCKER LAB")
        pdf.setFont("Helvetica-Bold", 24)
        pdf.drawString(36, h - 85, f"{i}. {title}")
        pdf.setFont("Helvetica", 11)
        pdf.drawString(36, h - 112, "Firefox runs in Docker and displays through a local web interface.")
        pdf.setFillColor(colors.HexColor("#edf2f6"))
        pdf.roundRect(36, h - 161, w - 72, 32, 4, fill=1, stroke=0)
        pdf.setFillColor(colors.HexColor("#17324d"))
        pdf.setFont("Courier", min(10, (w - 92) / (len(command) * 0.6)))
        pdf.drawString(46, h - 149, command)
        pdf.drawImage(str(ROOT / "screenshots" / screenshot), 36, h - 520,
                      width=w - 72, height=320, preserveAspectRatio=True, anchor="c")
        pdf.setFont("Helvetica", 10)
        pdf.drawString(36, h - 540, "Captured from the RHEL 10 VirtualBox desktop.")
        pdf.line(36, 40, w - 36, 40)
        pdf.drawString(36, 25, "Graphical Firefox in Docker")
        pdf.drawRightString(w - 36, 25, f"{i + 1} / {len(STEPS) + 1}")
        pdf.showPage()
    pdf.save()


if __name__ == "__main__":
    build()
