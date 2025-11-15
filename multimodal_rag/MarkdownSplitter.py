from typing import List

from langchain_core.documents import Document


class MarkdownSplitter:
    """Class to split a markdown file into smaller chunks."""



    def process_md_file(self,md_file:str)->List[Document]:


