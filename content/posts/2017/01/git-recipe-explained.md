---
title: "The Git Recipe Explained"
date: 2017-01-11 08:00:00+0100
tags: [ automation ]
---
Git is a pretty complex tool, so most novices [try to cheat their way through](https://xkcd.com/1597/) with arcane recipes.

As it's always better to [understand what you're doing](/2008/09/knowledge-or-recipes/) instead of a [google-and-paste approach](/2011/08/road-to-complex-designs-is-paved-with/), let's analyze a pretty common one:
<!--more-->
{{<note warn>}}
This article was written in January 2017. Git hasn't changed much since then, but many repositories (including new GitHub repositories) now use **main** instead of **master** as the default branch name.
{{</note>}}

```
git init
```

Git tracks changes in a distributed, eventually consistent database implemented with many small files in the .git directory. **git init** initializes that database within the .git subdirectory of the current directory.

```
git remote add origin https://github.com/username/repository
```

Git can synchronize the local database with multiple remote databases (repositories). Remote repositories are added with the **git remote add** command that [takes at least two arguments](https://git-scm.com/docs/git-remote):

- The nickname of the remote repository;
- The URI to access the remote repository.

{{<note info>}}
The URI used to access remote repository can use non-HTTP(S) methods, for example SSH.
{{</note>}}

All recipes call the remote repository **origin**. It would be much better to give it a descriptive name, for example **git remote add github *url***.

```
git pull origin master
```

Git pull synchronizes the local database with the remote database. The first parameter is the name of the remote database; the second one is the branch (or branches) you want to synchronize. What the above command *really* does is synchronize the local database with the *master* branch of the *origin* database, and unless you use some interesting branching tricks or work with multiple remote repositories, **git pull** doesn't need any parameters.

{{<note info>}}
To be precise, the **git pull** command pulls down the changes from the remote repository and *merges* them with the local database, allowing you to incorporate changes made by other users into your local source files even though the source files have already been modified.
{{</note>}}

```
touch 'some text' >> some_file.txt   # or windows equivalent
```

They wanted to say *make the changes you want to make*, but that would be too obvious.

```
git add some_file.text    #or 'git add .' for all
```

**Git add** adds a snapshot of the specified files to the [*staging area*](http://softwareengineering.stackexchange.com/questions/119782/what-does-stage-mean-in-git) (prepares them for commit). You can remove the files from the staging area if needed (**git status** will tell you how), or replace them with newer versions with another **git add** command without modifying **git** repositories.

{{<note info>}}
To see which files have been modified (or haven't been added to the git database yet), use **git status**.
{{</note>}}

```
git commit -m 'a comment'
```

**git commit** logs the changes from the staging area to the local repository. You can specify the commit message in the **-m** parameter or use a text editor to write a longer message.

```
git push origin master
```

**git push** synchronizes the changes made in the local repository with a remote repository. As with **git pull**, the two parameters specify the remote repository and branch, so **git push** with no additional parameters works in most scenarios.
