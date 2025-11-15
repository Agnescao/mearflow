

class Processor:
    """Class to process the input text."""
    def __init__(self):
        """Initialize the Processor class."""
        self.pdf_path=None
        self.md_dir= None
        self.md_file=None

    def upload_pdf(self, pdf_path):
        """Upload a PDF file to the server.

        Args:
            pdf_path (str): Path to the PDF file.
        """
        self.pdf_path = pdf_path
        parser = MarkdownParser()
        parser.parse_pdf_to_markdown(pdf_path)
        parser.split_markdown_to_documents()
        parser.save_documents_to_markdown()
        self.md_dir = parser.md_dir
        self.md_file = parser.md_file
        self.add_documents_to_milvus()
    def parse_pdf(self):
        """解析 pdf 文件 变成多个md 文件"""
        md_files_path = os.path.join(base_md_dir, 'md_files')
        delete_if_non_empty_dir(md_files_path)
        do_parse()
        if os.is_dir(md_files_path):

