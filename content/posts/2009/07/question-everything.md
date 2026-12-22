---
url: /2009/07/question-everything/
title: "Question Everything"
date: "2009-07-13T06:42:00.004+02:00"
tags: [ Internet ]
---
In [one of our discussions](/2009/06/internet-socialism-all-i-can-eat/), [Stretch provided an excellent graph](/2009/06/internet-socialism-all-i-can-eat/#comments) illustrating that the ISP competition seems to reduce prices almost linearly and [asked me in a later comment to justify the inverse relation between subscription charges and consumer choice](/2009/07/followup-all-i-can-eat/#comments).

{{<note update>}}
Unfortunately, the original graph is gone, but you'll get its gist from the rest of the blog post
{{</note>}}

You might consider this debate to be purely between Stretch and myself, but it's an interesting example of what you might need to do in daily your job. If you want to be a great networking engineer, you have to be prepared to question everything, including common wisdoms, "well-known truths", "common practices" and facts that look too good to be true. Ready? Let's go ...
<!--more-->
**Start with the source.** The graph came from [ars technica](https://arstechnica.com/) article [US broadband report: more popular, more expensive](https://arstechnica.com/telecom/news/2009/06/report-broadband-up-in-2009-for-seniors-low-income-groups.ars), which used the data from [Pew Internet](https://www.pewinternet.org/)'s [Home Broadband Adoption 2009](https://web.archive.org/web/20090712221420/http://www.pewinternet.org/~/media/Files/Reports/2009/Home-Broadband-Adoption-2009.pdf) (archived) report. I had a "somewhat" biased opinion (I'm playing the devil's advocate here), but this clearly falls into "looks too good to be true" category. Anyhow, if you want to understand what's being reported, you have to go as far back to the original data as possible; in our case, read the Pew Internet's report, not the summary provided by ars technica (although they did a good job).

**The obvious conclusion.** Looking at the graph, the message is simple: whenever there's competition, the prices go down. Are you happy with this explanation? Do you question its validity? Do you understand what the underlying unknown variables might be?

**Find the alternatives.** Whenever something looks too good, consider the alternatives. How about this: it's easy to have low prices in urban environment with very high population density (Manhattan, London, Paris, Vienna or Singapore). It's also obvious that there's a lot of competition there (everyone tries to cherry-pick these customers). The rural places have low population density, therefore higher prices (assuming the prices somewhat reflect the actual cost of providing services) and almost no competition. The low population density would thus automatically correlate higher prices (assuming they are related to higher costs) with low competition. Are there any other alternative explanations? Give them in the comments.

**Evaluate the alternatives.** Do you find the second scenario viable? I'm not claiming it's correct, I'm trying to nudge you to think. Can you find enough information in the graph, the article or the report to decide which explanation is valid? Document you findings in the comments.

**Why does this matter?** Why should you as a network engineer invest your time in this process? You're constantly bombarded with "facts" nicely laid out in [media articles](/2009/06/new-wireless-dos-attacks-maybe-not/), design guides, [performance charts](/2009/05/how-is-device-throughput-defined/) or whitepapers. Do you accept the "fact" that a router should belong to at most three OSPF areas and that an area should have at most 50 routers ... or are you trying to understand what the actual limitations are? Are you happy to be mediocre and [use simple recipes (without knowing where they come from)](/2008/09/knowledge-or-recipes/) or will you try to become innovative by understanding the in-depth details and using them to your advantage? Are you willing to digest whatever media throws at you or do you want to form your own opinion? [The choice is yours](https://www.arrod.co.uk/essays/matrix.php).
