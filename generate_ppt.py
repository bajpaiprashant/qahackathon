from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def create_presentation():
    prs = Presentation()

    # Slide 1: Title Slide
    slide_layout = prs.slide_layouts[0] # Title layout
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = "QAHub AI Hackathon 2026"
    subtitle.text = "Multi-Agent QA Automation Suite\nCreated by: bajpaiprashant"

    # Slide 2: What is it about?
    slide_layout = prs.slide_layouts[1] # Bullet layout
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    body = slide.placeholders[1]
    
    title.text = "What is the QA Automation Suite?"
    tf = body.text_frame
    tf.text = "An end-to-end AI-powered QA system capable of testing ANY web application autonomously."
    
    p = tf.add_paragraph()
    p.text = "Requirements Ingestion: Fetches features from URLs, PDFs, or text."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Live DOM Capture: Navigates applications via Playwright MCP mimicking real users."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Test Generation & Execution: Auto-codes complex UI (TypeScript) and API (Pytest) scripts."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Full integrations: Dispatches bugs to Jira & plans to Confluence automatically."
    p.level = 1

    # Slide 3: Architecture
    str_to_slide(prs, "Architecture Workflow", [
        "1. Web Dashboard gathers User definitions & env files",
        "2. Generic Orchestrator (Claude 4.6) plans the entire operational pipeline",
        "3. Setup App Wizard builds dynamic tracking configurations",
        "4. Output execution piped back through SSE streams to visual dash"
    ])

    # Slide 4: Real-time UI Dashboard
    str_to_slide(prs, "The Web Dashboard Central Agent", [
        "Interactive Form builder handling Requirements and URL endpoints.",
        "Deep backend execution decoupled completely via async subprocesses.",
        "Glassmorphism styling matching high-premium modern SAAS platforms.",
        "Generates Playwright framework ready configs (Cursor configs)."
    ])

    # Slide 5: Instructions to Run
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    body = slide.placeholders[1]
    
    title.text = "How to Run the Framework"
    tf = body.text_frame
    tf.text = "Step 1: Install Requirements"
    
    p = tf.add_paragraph()
    p.text = "pip install -r agents/requirements.txt"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Step 2: Start the Central UI Dashboard"
    
    p = tf.add_paragraph()
    p.text = "Run 'uvicorn ui_server:app --reload' in the root directory"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Step 3: Point the framework"
    
    p = tf.add_paragraph()
    p.text = "Open http://127.0.0.1:8000, upload requirement specs and hit 'Run Agents'."
    p.level = 1

    # Slide 6: Summary
    str_to_slide(prs, "Conclusion", [
        "Self-healing locators bypassing flaky DOMs.",
        "Zero setup required for any new Single Page Application (SPA).",
        "A true scalable Multi-Agent system saving thousands of QA hours."
    ])
    
    output_path = "QAHub_Hackathon_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation generated at {output_path}")

def str_to_slide(prs, title_str, bullet_points):
    layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(layout)
    slide.shapes.title.text = title_str
    
    tf = slide.placeholders[1].text_frame
    if bullet_points:
        tf.text = bullet_points[0]
        for point in bullet_points[1:]:
            p = tf.add_paragraph()
            p.text = point
    return slide

if __name__ == "__main__":
    create_presentation()
