import fitz # 导入 PyMuPDF

file_path = r"D:\workspace\pythonworkspace\chuanzhi\rag_project_empty\datas\files\pdfs\LangGraph先导.pdf"

def extract_text_from_pdf(file_path):
    doc = fitz.open(file_path)
    text = ""
    for page_num in range(doc.page_count):
        # print(f"正在处理第 {page_num + 1} 页...")
        page = doc.load_page(page_num)
        page_text = page.get_text() # 获取页面文本
        text += page_text
    doc.close()
    return  text

if __name__ == "__main__":
    text = extract_text_from_pdf(file_path)
    print(text)