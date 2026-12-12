import zipfile, os
zip_file_path = 'project.zip'
zipf = zipfile.ZipFile(zip_file_path, 'w', zipfile.ZIP_DEFLATED)
ignored_dirs = {'node_modules', 'dist', '.git'}
ignored_files = {'project.zip', 'project.tar.gz'}

for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in ignored_dirs]
    for file in files:
        if file not in ignored_files:
            file_path = os.path.join(root, file)
            arc_name = os.path.relpath(file_path, '.')
            zipf.write(file_path, arc_name)
zipf.close()
