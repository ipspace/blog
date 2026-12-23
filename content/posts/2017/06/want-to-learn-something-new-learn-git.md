---
date: 2017-06-12T09:36:00.000+02:00
tags: [ automation ]
title: Want to Learn Something New? Learn Git!
url: /2017/06/want-to-learn-something-new-learn-git/
---
If you came to me as a networking engineer and said "*there's one new thing I want to learn that's outside of my $dayjob*", I'd probably say "*invest some serious time into learning Git (beyond [memorizing the quick recipes](https://xkcd.com/1597/)) if you haven't done that already*."

{{<note warn>}}
Full disclosure: not so long ago I tried to avoid Git as much as possible... and then it suddenly clicked ;)
{{</note>}}
<!--more-->
First step: **you need version control**. I hope we're all beyond this step, so I won't spend time telling you why this matters. You'll figure it out the first time you save a mangled file and realize you have no backup.

You don't need a fancy tool at this step. It could be something really simple like Dropbox versioning.

Second step: **you need to know what changed**. You've probably experienced that moment when nothing works... and yet everyone claims nothing has changed. Having decent version control software that helps you figure out *who* changed *what* at *what time* is a gift from the heavens in those moments.

Trust me, you need such a tool even if you're a lone wolf (or a one-man IT team). Being able to figure out what changes you made always beats the alternatives.

{{<note info>}}
I did tell you to keep all your files under version control, right? Without that discipline, no tool can save the day.
{{</note>}}

Third step: **teamwork**. There are tons of version control tools on the market, and most of them use the same process: when you need to change a file, you grab it, and nobody else can touch it until you release it. Such an approach would never work for massive collaboration projects like the Linux kernel (the project that Git was written to handle), so it's no wonder that Git doesn't have the same limitations.

You can change whatever file you want with Git, and it will happily merge your changes with changes made by other people as long as they don't overlap... and assuming you use text files. One more reason why YAML is a better data store format than an Excel spreadsheet ;)

Cherry-on-the-cake: **branches**. Having a distributed teamwork tool is nice, but I usually work alone and was pretty happy using Subversion. However, once [Scott Lowe](https://www.ipspace.net/Author:Scott_Lowe) demonstrated Git branches during the [Building Network Automation Solutions online course](https://www.ipspace.net/Building_Network_Automation_Solutions), I was totally hooked.

Imagine you're changing configuration files and have to switch over to the "public" version to do some troubleshooting. Git can do that in seconds.

Imagine you want to try out several ideas, but are not sure whether they'll work. Git allows you to create as many branches as you need, and in the end cherry-pick the changes from individual branches when merging them into the final solution... or as one of the attendees of the network automation online course said, "*So I can stop naming Python files 'script.1.1.py':) ?*"

Finally, you'll benefit from using Git even if you're not doing any network automation. Leslie Carr had a [great presentation at RIPE71](https://ripe71.ripe.net/archives/video/154/) explaining how you can use Git to manage configuration files.

Wondering what the commands in a typical Git recipe really do? I explained them in [The Git Recipe Explained](/2017/01/git-recipe-explained/).

Persuaded? I collected Git resources I found useful as the [*additional recommended self-study materials*](http://automation.ipspace.net/Public:1-Getting_Started#Self-study_materials) for the [network automation course](https://www.ipspace.net/Building_Network_Automation_Solutions).
