'''
libgen-dl

libgen-dl is a CLI that lets you download books from LibGen in the language of your choice.
The program works by scrapping the download links from the website using the BeautifulSoup4 module.
If anyone is using this program and would like to see more features in it, do open an issue on my GitHub here:

https://github.com/johnerinjery/libgen-dl/issues

'''

# imports

import argparse
from tabulate import tabulate
from definitions import *

# setting up the parser - refer to Argparse documentation for more information

parser = argparse.ArgumentParser(prog="libgen-dl", usage="libgen-dl [options]", description="libgen-dl is a CLI to download material from Library Genesis", epilog="In case of bugs or feedback open an issue in the github repository", formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("-l", "--title", action="store", help="The Title of the book required. Note that LibGen requires titles to match exactly", metavar="")
parser.add_argument("-ext", action="store", help="Filter by file extension, eg: pdf, epub. Default is all", default="all", metavar="")

# main body of the program
name = parser.parse_args().title
ext = parser.parse_args().ext

print("working...")

table_page_markdown = return_markdown(search_url(name))
table_list_1 = table_list_generator(table_page_markdown)
table_list_ext_corrected = []

# this is where the formats are chosen. At present you can only search for one format at a time.
if ext == "all":
    table_list_ext_corrected = table_list_1
else:
    table_list_ext_corrected = [d for d in table_list_1 if d.get("ext") == ext]

# this block formats the table to be displayed and displays it. It looks ugly - to be cleaned up later.
table = [[i + 1, truncate(wrap(r["title"].strip()), 90), truncate(r["author"].strip()), truncate(r["publisher"], 12), truncate(r["year"].strip(),10 ), truncate(r["lang"].strip(), 10), truncate(r["pages"].strip(), 15), r["size"], r["ext"]] for i, r in enumerate(table_list_ext_corrected)]
print(tabulate(table, headers =["S.no", "Title", "Author", "Publisher", "Year", "Lang", "Pages", "Size", "Ext"], tablefmt="grid" ))

# this block takes user input produces a to-be-downloaded list
s_no = input("\n\nEnter required S.no (eg: 1,2,3..)\nPress Enter to exit: ")
if s_no == "":
    exit()
indices_ = [int(c.strip()) - 1 for c in s_no.split(",")]
indices = parse_choices(indices_, len(table_list_ext_corrected))
list_to_download = [table_list_ext_corrected[i] for i in indices]

# download and wrap up
for i in list_to_download:
    print(f"downloading {i["title"]}...")
    download_as_pdf(i["title"], scrape_download_link(return_markdown(base_url + i["link"])))
print("done!")