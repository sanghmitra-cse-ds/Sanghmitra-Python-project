sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % git init
Initialized empty Git repository in /Users/sanghmitrashakya/Downloads/python-projects-main/.git/
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % git add .
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % git commit -m "first commit"
[main (root-commit) 7962f8e] first commit
 11 files changed, 1254 insertions(+)
 create mode 100644 .idea/.gitignore
 create mode 100644 .idea/inspectionProfiles/profiles_settings.xml
 create mode 100644 .idea/misc.xml
 create mode 100644 .idea/modules.xml
 create mode 100644 .idea/pythonproject1.iml
 create mode 100644 .idea/vcs.xml
 create mode 100644 2nd.py
 create mode 100644 main.py
 create mode 100644 pyproject.toml
 create mode 100644 requirements.txt
 create mode 100644 uv.lock
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % git remote add originhttps://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.git
usage: git remote add [<options>] <name> <url>

    -f, --[no-]fetch      fetch the remote branches
    --[no-]tags           import all tags and associated objects when fetching
                          or do not fetch any tag at all (--no-tags)
    -t, --[no-]track <branch>
                          branch(es) to track
    -m, --[no-]master <branch>
                          master branch
    --[no-]mirror[=(push|fetch)]
                          set up remote as a mirror to push to or fetch from

sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % git remote add origin https://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.git 
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % git remote a
dd origin https://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.git 
error: remote origin already exists.
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % https://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.git
zsh: no such file or directory: https://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.git
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % >....       
                          master branch
    --[no-]mirror[=(push|fetch)]                          set up remote as a mirror to push to or fetch from 
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % git remote add origin https://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.git sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % git remote a dd origin https://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.git 
error: remote origin already exists.sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % https://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.gitclear
zsh: parse error near `<'
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % git push -u origin main
Enumerating objects: 15, done.
Counting objects: 100% (15/15), done.
Delta compression using up to 10 threads
Compressing objects: 100% (14/14), done.
Writing objects: 100% (15/15), 76.04 KiB | 10.86 MiB/s, done.
Total 15 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % git add requirements.txt
git commit -m "Add gunicorn"
git push
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
Everything up-to-date
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % echo "" >> requirements.txt
echo "gunicorn" >> requirements.txt
git add requirements.txt
git commit -m "Add gunicorn"
git push
[main 2564198] Add gunicorn
 1 file changed, 0 insertions(+), 0 deletions(-)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 10 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 294 bytes | 294.00 KiB/s, done.
Total 3 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (2/2), completed with 2 local objects.
To https://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.git
   7962f8e..2564198  main -> main
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % printf "\ngunicorn\n" >> requirements.txt
git add requirements.txt
git commit -m "Add gunicorn"
git push
[main 943506f] Add gunicorn
 1 file changed, 0 insertions(+), 0 deletions(-)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 10 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 296 bytes | 296.00 KiB/s, done.
Total 3 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (2/2), completed with 2 local objects.
To https://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.git
   2564198..943506f  main -> main
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % printf "\ngunicorn\n" >> requirements.txt
git add requirements.txt
git commit -m "Add gunicorn"
git push
[main 82d3d43] Add gunicorn
 1 file changed, 0 insertions(+), 0 deletions(-)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 10 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 296 bytes | 296.00 KiB/s, done.
Total 3 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (2/2), completed with 2 local objects.
To https://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.git
   943506f..82d3d43  main -> main
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % head -n 75 requirements.txt > req_clean.txt
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % mv req_clean.txt requirements.txt
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % echo "gunicorn" >> requirements.txt
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % git add requirements.txt && git commit -m "Fix encoding in requirements.txt" && git push 
[main c4e9d13] Fix encoding in requirements.txt
 1 file changed, 0 insertions(+), 0 deletions(-)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 10 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 298 bytes | 298.00 KiB/s, done.
Total 3 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (2/2), completed with 2 local objects.
To https://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.git
   82d3d43..c4e9d13  main -> main
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % iconv -f UTF-16 -t UTF-8 requirements.txt | grep -v "gunicorn" > req_utf8.txt
mv req_utf8.txt requirements.txt
echo "gunicorn" >> requirements.txt
git add requirements.txt && git commit -m "Convert requirements.txt to UTF-8 and add gunicorn" && git push
[main 6b4c80b] Convert requirements.txt to UTF-8 and add gunicorn
 1 file changed, 0 insertions(+), 0 deletions(-)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 10 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 1.03 KiB | 1.03 MiB/s, done.
Total 3 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (1/1), completed with 1 local object.
To https://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.git
   c4e9d13..6b4c80b  main -> main
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main % cat << 'EOF' > requirements.txt
dash
dash-bootstrap-components
gunicorn
EOF
git add requirements.txt && git commit -m "Clean requirements.txt" && git push
[main 757ca74] Clean requirements.txt
 1 file changed, 2 insertions(+), 75 deletions(-)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 10 threads
Compressing objects: 100% (2/2), done.
Writing objects: 100% (3/3), 304 bytes | 304.00 KiB/s, done.
Total 3 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (1/1), completed with 1 local object.
To https://github.com/sanghmitra-cse-ds/Sanghmitra-Python-project.git
   6b4c80b..757ca74  main -> main
sanghmitrashakya@Sanghmitras-MacBook-Air python-projects-main %
