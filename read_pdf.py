from pypdf import PdfReader
import sys

def read_pdf(file_path, start_page, end_page):
    reader = PdfReader(file_path)
    total_pages = len(reader.pages)
    
    # Ensure end_page does not exceed total_pages
    end_page = min(end_page, total_pages)
    
    content = ""
    for i in range(start_page, end_page):
        content += f"--- Page {i+1} ---\n"
        content += reader.pages[i].extract_text() + "\n"
    
    return content

if __name__ == "__main__":
    # Command line: python read_pdf.py path start_page num_pages
    path = sys.argv[1]
    start = int(sys.argv[2])
    num = int(sys.argv[3])
    print(read_pdf(path, start, start + num))
