---
permalink: /
title: ""
excerpt: "About me"
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

I am a third-year PhD Student in Natural Language Processing at the University of Cambridge’s [Language Technology Lab](https://ltl.mmll.cam.ac.uk/), supervised by [Nigel Collier](https://sites.google.com/site/nhcollier/home) and [Ivan Vulić](https://sites.google.com/site/ivanvulic/). I am currently a visiting PhD student at the [Stanford AI Lab](https://ai.stanford.edu/) / [NLP Group](https://nlp.stanford.edu/), working with [Diyi Yang](https://cs.stanford.edu/~diyiy/).

I work broadly on **human-centered NLP**, with a focus on personalization, human–AI collaboration, user modeling, and privacy. I believe that for AI to benefit society, we must put people at the center of how we design, build, and use it.

**User Modeling and Personalization**<br>
How can AI systems develop a nuanced understanding of each person’s preferences, intentions, and needs as these evolve over time?&nbsp;[[Personalized Judge](https://aclanthology.org/2024.findings-emnlp.592/)&nbsp;· [Memory-Aware RM](https://arxiv.org/abs/2610.31272)]
{:.research-direction}

**Human–AI Collaboration**<br>
As AI agents become more capable, when should they take the lead and when should they consult us? How can we guide and oversee their work?&nbsp;[[Value of Information](https://aclanthology.org/2026.acl-long.1987/)]
{:.research-direction}

**Privacy**<br>
How can we deploy AI systems safely and responsibly while giving people control over the personal information these systems retain and share?&nbsp;[[UnDIAL](https://aclanthology.org/2025.naacl-long.444/)&nbsp;· [Privacy-R1](https://aclanthology.org/2026.acl-long.2130/)]
{:.research-direction}

Previously, I earned my bachelor’s and master’s degrees at the University of Pennsylvania, where I was advised by [Chris Callison-Burch](https://www.cis.upenn.edu/~ccb/). I have also interned at Amazon, Roblox, and Sequoia Capital China (Hongshan).

---

<style>
@media (min-width:57.8125em){
  #main,.masthead__inner-wrap,.page__footer footer{max-width:1280px}
  #main > .page{padding-right:0}
}
.page__content .research-direction{margin-bottom:.85em}
.page__content > p:has(~ hr) a{white-space:nowrap}
.page__content a.paper-author{color:#2e7180;text-decoration:none;white-space:nowrap}
.page__content a.paper-author strong{color:#333}
.page__content a.paper-author:hover,.page__content a.paper-author:focus-visible{color:#28778e;text-decoration:underline;text-underline-offset:2px}

.page__content .pub-refs{display:inline-flex;align-items:center;vertical-align:middle;gap:6px;margin-left:.35em;line-height:1}
.page__content .pub-refs a{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;box-sizing:border-box;height:27px}
.page__content .pub-scholar{background:#f6f9ff;color:#185abc;border:1px solid #c6d7f2;border-radius:5px;font-size:14px;font-weight:600;font-variant-numeric:tabular-nums;gap:5px;padding:0 7px 0 4px}
.page__content .pub-scholar svg{display:block;flex-shrink:0}
.page__content .pub-scholar:hover{background:#e5efff;border-color:#8fb5f2}
.page__content .pub-repo{width:28px;color:#24292f;font-size:22px}
.page__content .pub-repo:hover{color:#28778e}
.page__content .pub-refs a:focus-visible{outline:2px solid #1765ce;outline-offset:2px}
</style>

### Selected Publications

[Can LLM be a Personalized Judge?](https://aclanthology.org/2024.findings-emnlp.592/)  
<a class="paper-author" href="https://dong-river.github.io/"><strong>Yijiang River Dong</strong></a>, <a class="paper-author" href="https://www.languagesciences.cam.ac.uk/people/tiancheng-hu">Tiancheng Hu</a>, <a class="paper-author" href="https://sites.google.com/site/nhcollier/home">Nigel Collier</a>  
EMNLP Findings <span class="pub-refs"><a class="pub-scholar" data-paper="2406.11657" href="https://arxiv.org/abs/2406.11657" title="181 citations on Google Scholar · Open arXiv" aria-label="181 citations on Google Scholar · Open arXiv · 2406.11657"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="#4285f4" d="M12 1 0 10.5l12 9.4z"/><path fill="#1967d2" d="M12 1v18.9l12-9.4z"/><circle cx="12" cy="16.6" r="6.9" fill="#a0c3ff"/><path fill="#76a7fa" d="M5.1 16.6a6.9 6.9 0 0 1 13.8 0Z"/></svg><span>181</span></a><a class="pub-repo" href="https://github.com/dong-river/Personalized-Judge" title="GitHub · dong-river/Personalized-Judge" aria-label="GitHub · dong-river/Personalized-Judge"><i class="fab fa-github" aria-hidden="true"></i></a></span>

[Value of Information: A Framework for Human–Agent Communication](https://aclanthology.org/2026.acl-long.1987/)  
<a class="paper-author" href="https://dong-river.github.io/"><strong>Yijiang River Dong</strong></a>, <a class="paper-author" href="https://www.languagesciences.cam.ac.uk/people/tiancheng-hu">Tiancheng Hu</a>, <a class="paper-author" href="https://www.zackhui.com/">Zheng Hui</a>, <a class="paper-author" href="https://caiqizh.github.io/">Caiqi Zhang</a>, <a class="paper-author" href="https://sites.google.com/site/ivanvulic/">Ivan Vulić</a>, <a class="paper-author" href="https://www.mit.edu/~abobu/">Andreea Bobu</a>, <a class="paper-author" href="https://sites.google.com/site/nhcollier/home">Nigel Collier</a>  
ACL 2026 (Oral) <span class="pub-refs"><a class="pub-scholar" data-paper="2601.06407" href="https://arxiv.org/abs/2601.06407" title="44 citations on Google Scholar · Open arXiv" aria-label="44 citations on Google Scholar · Open arXiv · 2601.06407"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="#4285f4" d="M12 1 0 10.5l12 9.4z"/><path fill="#1967d2" d="M12 1v18.9l12-9.4z"/><circle cx="12" cy="16.6" r="6.9" fill="#a0c3ff"/><path fill="#76a7fa" d="M5.1 16.6a6.9 6.9 0 0 1 13.8 0Z"/></svg><span>44</span></a><a class="pub-repo" href="https://github.com/dong-river/VOI_communication" title="GitHub · dong-river/VOI_communication" aria-label="GitHub · dong-river/VOI_communication"><i class="fab fa-github" aria-hidden="true"></i></a></span>

[UNDIAL: Self-Distillation with Adjusted Logits for Robust Unlearning in Large Language Models](https://aclanthology.org/2025.naacl-long.444/)  
<a class="paper-author" href="https://dong-river.github.io/"><strong>Yijiang River Dong</strong></a>, <a class="paper-author" href="https://www.amazon.science/author/hongzhou-lin">Hongzhou Lin</a>, <a class="paper-author" href="https://misha.belkin-wang.org/">Mikhail Belkin</a>, <a class="paper-author" href="https://www.amazon.science/author/ramon-huerta">Ramon Huerta</a>, <a class="paper-author" href="https://sites.google.com/site/ivanvulic/">Ivan Vulić</a>  
NAACL 2025 <span class="pub-refs"><a class="pub-scholar" data-paper="2402.10052" href="https://arxiv.org/abs/2402.10052" title="130 citations on Google Scholar · Open arXiv" aria-label="130 citations on Google Scholar · Open arXiv · 2402.10052"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="#4285f4" d="M12 1 0 10.5l12 9.4z"/><path fill="#1967d2" d="M12 1v18.9l12-9.4z"/><circle cx="12" cy="16.6" r="6.9" fill="#a0c3ff"/><path fill="#76a7fa" d="M5.1 16.6a6.9 6.9 0 0 1 13.8 0Z"/></svg><span>130</span></a><a class="pub-repo" href="https://github.com/dong-river/LLM_unlearning" title="GitHub · dong-river/LLM_unlearning" aria-label="GitHub · dong-river/LLM_unlearning"><i class="fab fa-github" aria-hidden="true"></i></a></span>

[Memory-Aware Reward Modeling: Learning Human Preferences for LLM Memory Use](https://arxiv.org/abs/2610.31272)  
<a class="paper-author" href="https://dong-river.github.io/"><strong>Yijiang River Dong</strong></a>\*, <a class="paper-author" href="https://zexuehe.github.io/">Zexue He</a>\*, <a class="paper-author" href="https://www.gov.sot.tum.de/en/soc/team/yu/">Cheng Yu</a>\*, <a class="paper-author" href="https://www.languagesciences.cam.ac.uk/people/tiancheng-hu">Tiancheng Hu</a>, <a class="paper-author" href="https://michryan.com/">Michael J. Ryan</a>, <a class="paper-author" href="https://janbatzner.github.io/">Jan Batzner</a>, <a class="paper-author" href="https://www.zackhui.com/">Zheng Hui</a>, <a class="paper-author" href="https://www.hbs.edu/faculty/profile/1460116">Shaolong Wu</a>, <a class="paper-author" href="https://civicmachines.com/">Orestis Papakyriakopoulos</a>, <a class="paper-author" href="https://digitaleconomy.stanford.edu/person/sandy-pentland/">Alex Pentland</a>, <a class="paper-author" href="https://sites.google.com/site/nhcollier/home">Nigel Collier</a>, <a class="paper-author" href="https://jiaxin-pei.github.io/">Jiaxin Pei</a>  
arXiv preprint, 2026 <span class="pub-refs"><a class="pub-scholar" data-paper="2610.31272" href="https://arxiv.org/abs/2610.31272" title="1 citation on Google Scholar · Open arXiv" aria-label="1 citation on Google Scholar · Open arXiv · 2610.31272"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="#4285f4" d="M12 1 0 10.5l12 9.4z"/><path fill="#1967d2" d="M12 1v18.9l12-9.4z"/><circle cx="12" cy="16.6" r="6.9" fill="#a0c3ff"/><path fill="#76a7fa" d="M5.1 16.6a6.9 6.9 0 0 1 13.8 0Z"/></svg><span>1</span></a><a class="pub-repo" href="https://github.com/dong-river/memory-aware-RM" title="GitHub · dong-river/memory-aware-RM" aria-label="GitHub · dong-river/memory-aware-RM"><i class="fab fa-github" aria-hidden="true"></i></a></span>

[Privacy-R1: Privacy-Aware Multi-LLM Agent Collaboration via Reinforcement Learning](https://aclanthology.org/2026.acl-long.2130/)  
<a class="paper-author" href="https://www.zackhui.com/">Zheng Hui</a>, <a class="paper-author" href="https://dong-river.github.io/"><strong>Yijiang River Dong</strong></a>, <a class="paper-author" href="https://aclanthology.org/people/sanhanat-sivapiromrat/">Sanhanat Sivapiromrat</a>, <a class="paper-author" href="https://eehsan.github.io/">Ehsan Shareghi</a>, <a class="paper-author" href="https://sites.google.com/site/nhcollier/home">Nigel Collier</a>  
ACL 2026 <span class="pub-refs"><a class="pub-scholar" data-paper="2510.16054" href="https://arxiv.org/abs/2510.16054" title="19 citations on Google Scholar · Open arXiv" aria-label="19 citations on Google Scholar · Open arXiv · 2510.16054"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="#4285f4" d="M12 1 0 10.5l12 9.4z"/><path fill="#1967d2" d="M12 1v18.9l12-9.4z"/><circle cx="12" cy="16.6" r="6.9" fill="#a0c3ff"/><path fill="#76a7fa" d="M5.1 16.6a6.9 6.9 0 0 1 13.8 0Z"/></svg><span>19</span></a><a class="pub-repo" href="https://github.com/zackhuiiiii/Privacy-R1" title="GitHub · zackhuiiiii/Privacy-R1" aria-label="GitHub · zackhuiiiii/Privacy-R1"><i class="fab fa-github" aria-hidden="true"></i></a></span>

[TRIDENT: Benchmarking LLM Safety in Finance, Medicine, and Law](https://arxiv.org/abs/2507.21134)  
<a class="paper-author" href="https://www.zackhui.com/">Zheng Hui</a>, <a class="paper-author" href="https://dong-river.github.io/"><strong>Yijiang River Dong</strong></a>, <a class="paper-author" href="https://eehsan.github.io/">Ehsan Shareghi</a>, <a class="paper-author" href="https://sites.google.com/site/nhcollier/home">Nigel Collier</a>  
COLM 2026 <span class="pub-refs"><a class="pub-scholar" data-paper="2507.21134" href="https://arxiv.org/abs/2507.21134" title="35 citations on Google Scholar · Open arXiv" aria-label="35 citations on Google Scholar · Open arXiv · 2507.21134"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="#4285f4" d="M12 1 0 10.5l12 9.4z"/><path fill="#1967d2" d="M12 1v18.9l12-9.4z"/><circle cx="12" cy="16.6" r="6.9" fill="#a0c3ff"/><path fill="#76a7fa" d="M5.1 16.6a6.9 6.9 0 0 1 13.8 0Z"/></svg><span>35</span></a><a class="pub-repo" href="https://github.com/zackhuiiiii/TRIDENT" title="GitHub · zackhuiiiii/TRIDENT" aria-label="GitHub · zackhuiiiii/TRIDENT"><i class="fab fa-github" aria-hidden="true"></i></a></span>

<script>
(function () {
  const marks = [...document.querySelectorAll('a[data-paper]')];
  let latest = '2026-12-25';
  if (!marks.length || location.protocol === 'file:') return;
  const preview = ['localhost', '127.0.0.1'].includes(location.hostname);
  const url = preview ? '/counts.json' : 'https://raw.githubusercontent.com/dong-river/dong-river.github.io/scholar-counts/counts.json';
  async function refresh() {
    try {
      const r = await fetch(url, {credentials:'omit',cache:'no-cache',referrerPolicy:'no-referrer'});
      if (!r.ok) return;
      const {counts, as_of} = await r.json();
      if (!/^\d{4}-\d{2}-\d{2}$/.test(as_of) || as_of < latest || as_of > new Date().toISOString().slice(0,10)) return;
      const nums = marks.map(a=>counts[a.dataset.paper]);
      if (!nums.every(n=>Number.isSafeInteger(n) && n>0 && n<100000000)) return;
      marks.forEach((a,i)=>{
        const n=nums[i];
        a.querySelector('span').textContent=String(n);
        a.title=n+(n===1?' citation':' citations')+' on Google Scholar · Open arXiv';
        a.setAttribute('aria-label', a.title+' · '+a.dataset.paper);
      });
      latest=as_of;
    } catch (_) { /* Keep the previous counts on any failure. */ }
  }
  refresh();
  setInterval(refresh, preview ? 900000 : 86400000);
})();
</script>
