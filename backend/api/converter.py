from fastapi import APIRouter, UploadFile, File, Response, HTTPException
import pypandoc
import typst

router = APIRouter()

TYPST_TEMPLATE = """
#set page(
  paper: "a4",
  margin: 2.5cm,
  numbering: "1 / 1",
  number-align: right
)

#set text(
  font: ("Liberation Sans", "DejaVu Sans", "sans-serif"),
  size: 11pt
)

#set par(leading: 0.75em)

#show heading: it => [
  #v(1.2em)
  #text(fill: rgb("#1a5fb4"))[#it]
  #v(1.2em)
]

#show link: it => text(fill: rgb("#3584e4"))[#it]

#show list: it => [
  #v(1.2em)
  #it
  #v(1.2em)
]

#show enum: it => [
  #v(1.2em)
  #it
  #v(1.2em)
]

#show raw.where(block: true): it => block(
  fill: rgb("#f6f8fa"),
  inset: 10pt,
  radius: 4pt,
  width: 100%,
  it
)

#set table(
  stroke: rgb("#e1e4e8"),
  inset: 10pt
)

"""

@router.post('/md-to-pdf', response_class=Response)
async def md_to_pdf(file: UploadFile = File(...)):
    """
    High-end Markdown-to-PDF pipeline using pypandoc and typst.
    """
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Empty file uploaded.")
        
    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="File must be valid UTF-8 text.")
        
    try:
        # Convert Markdown to Typst using pandoc with GitHub Flavored Markdown
        typst_body = pypandoc.convert_text(text, 'typst', format='gfm')
        
        # Prepend the design template to the converted body
        full_markup = TYPST_TEMPLATE + typst_body
        
        # Compile directly to PDF bytes bypassing the OS file system
        pdf_bytes = typst.compile(
            {"main.typ": full_markup.encode("utf-8")}
        )
        
        if not pdf_bytes:
            raise Exception("Typst compiler returned empty data.")
            
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Document Pipeline Failed: {str(e)}"
        )

    # Return the PDF file
    return Response(
        content=pdf_bytes,
        media_type='application/pdf',
        headers={'Content-Disposition': 'attachment; filename="converted.pdf"'}
    )
