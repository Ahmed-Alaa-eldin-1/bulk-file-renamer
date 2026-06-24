# bulk-file-renamer
A simple utility python script that renames multiple files based on a keyword.

This script was made in pypthon using the os library.
It renames multiple files by allowing the user to enter a folder path a keyword and a new name, any file containing the keyword entered by the user will be renamed to the new name and the file extension won't change.
However, since you cannot have multiple files with the same name and extension, if 2 files or more have the same extension and both contain the keyword, 1 file will be renamed exactly and a number (1, 2, 3, etc) will be added at the end of the name of the other files.
The script also ensures the user enters a valid path and notifies the user if no files containing the keyword were found.
