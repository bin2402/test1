from docx import Document
doc = Document()
doc.add_heading("Feature Doc Branch", 0)
doc.add_paragraph("\u8fd9\u662f feature/doc \u5206\u652f\u521b\u5efa\u7684 Word \u6587\u6863\u3002")
doc.save("hello.docx")
print("Word document created")
