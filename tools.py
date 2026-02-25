## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai_tools import PDFSearchTool
from crewai_tools import SerperDevTool

## Creating search tool
search_tool = SerperDevTool()

## Creating PDF reader tool
pdf_tool = PDFSearchTool()