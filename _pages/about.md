---
permalink: /
title: ""
excerpt: "About me"
author_profile: true
redirect_from:
  - /about/
  - /about.html
---

<div id="about">
  <p>I am a third-year PhD student in Artificial Intelligence at the University of Cambridge’s <a href="https://ltl.mmll.cam.ac.uk/">Language Technology Lab</a>, supervised by <a href="https://sites.google.com/site/nhcollier/home">Nigel Collier</a> and <a href="https://sites.google.com/site/ivanvulic/">Ivan Vulić</a>. I am currently a visiting PhD student at the <a href="https://ai.stanford.edu/">Stanford AI Lab</a> / <a href="https://nlp.stanford.edu/">NLP Group</a>, working with <a href="https://cs.stanford.edu/~diyiy/">Diyi Yang</a>.</p>
  <p>Previously, I earned my bachelor’s and master’s degrees at the University of Pennsylvania, where I was advised by <a href="https://www.cis.upenn.edu/~ccb/">Chris Callison-Burch</a>. I have also interned at Amazon, Roblox, and Sequoia Capital China (Hongshan).</p>
</div>

<section id="research" aria-labelledby="research-title">
  <div class="section-title"><h2 id="research-title">Research Interest</h2></div>
  <p class="summary">My research in <strong>human-centered NLP</strong> spans personalization, human–AI collaboration, user modeling, and privacy. I believe that for AGI to truly benefit humanity, it must understand us, and we must be able to understand it.</p>
  <div class="areas">
    <article class="area personalization">
      <svg class="area-art" aria-hidden="true" focusable="false" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M10 53v-4c0-7 7-12 19-12s19 5 19 12v4Z" fill="var(--wash)"/>
        <path d="M16 50c3-4 7-5 13-5s10 1 13 5" opacity=".55"/>
        <circle cx="29" cy="22" r="10.5" fill="white"/>
        <path d="M47 9v10m-5-5h10M53 21v6m-3-3h6" stroke-width="2.2"/>
        <circle cx="10.5" cy="30" r="2.2" fill="currentColor" stroke="none"/></svg>
      <div>
        <h3>User Modeling and Personalization</h3>
        <p>How can we build personal AI agents that model diverse user preferences, maintain long-term user memory, and adapt their behavior to users’ needs?&nbsp;[<a href="https://aclanthology.org/2024.findings-emnlp.592/">Personalized Judge</a>&nbsp;· <a href="https://arxiv.org/abs/2610.31272">Memory-Aware RM</a>]</p>
      </div>
    </article>

    <article class="area collaboration">
      <svg class="area-art" aria-hidden="true" focusable="false" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M16 11h21a9 9 0 0 1 9 9v8a9 9 0 0 1-9 9H23L12 44v-8a8.8 8.8 0 0 1-5-8v-8a9 9 0 0 1 9-9Z" fill="white"/>
        <path d="M33 26h16a8 8 0 0 1 8 8v7a8 8 0 0 1-5 7.4V55l-9-6H33a8 8 0 0 1-8-8v-7a8 8 0 0 1 8-8Z" fill="var(--wash)"/>
        <path d="M41 30.8c.7 4.6 2.1 6 6.7 6.7-4.6.7-6 2.1-6.7 6.7-.7-4.6-2.1-6-6.7-6.7 4.6-.7 6-2.1 6.7-6.7Z" fill="white"/>
        <path d="M16 21h19M16 27h5"/></svg>
      <div>
        <h3>Human–AI Collaboration</h3>
        <p>As AI agents become increasingly capable, how can we improve their ability to collaborate effectively with humans? How well can humans understand and oversee AI outputs?&nbsp;[<a href="https://aclanthology.org/2026.acl-long.1987/">Value of Information</a>]</p>
      </div>
    </article>

    <article class="area privacy">
      <svg class="area-art" aria-hidden="true" focusable="false" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M32 6c6 5 13 8 21 9v13c0 14-8 23-21 30C19 51 11 42 11 28V15c8-1 15-4 21-9Z" fill="var(--wash)"/>
        <path d="M25.5 28v-4a6.5 6.5 0 0 1 13 0v4"/><rect x="21.5" y="28" width="21" height="15.5" rx="3" fill="white"/>
        <circle cx="32" cy="34.6" r="2.1" fill="currentColor" stroke="none"/><path d="M32 35v3.5"/></svg>
      <div>
        <h3>Privacy</h3>
        <p>How can we deploy these AI systems in a responsible, safe, and privacy-preserving way?&nbsp;[<a href="https://aclanthology.org/2025.naacl-long.444/">UnDIAL</a>&nbsp;· <a href="https://aclanthology.org/2026.acl-long.2130/">Privacy-R1</a>]</p>
      </div>
    </article>
  </div>
</section>

<section id="publications" aria-labelledby="papers-title">
  <div class="section-title">
    <h2 id="papers-title"><span id="selected-publications">Selected Publications</span></h2>
  </div>
  <div class="visually-hidden" role="status" aria-live="polite" id="results"></div>
  <div class="papers">
    <article class="publication" id="judge">
      <div class="record">
        <div class="topics">
          <button class="topic-tag" type="button" disabled aria-pressed="false" data-topic="personalization" aria-label="Filter by Personalization">Personalization</button>
          <button class="topic-tag" type="button" disabled aria-pressed="false" data-topic="alignment" aria-label="Filter by Alignment">Alignment</button>
        </div>
        <h3><a href="https://aclanthology.org/2024.findings-emnlp.592/">Can LLM be a Personalized Judge?<svg class="ref-icon" aria-hidden="true" focusable="false" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 18 18 6M6.5 6H18v11.5"/></svg></a></h3>
        <p class="authors">
          <a class="paper-author" href="https://dong-river.github.io/"><strong>Yijiang River Dong</strong></a>,
          <a class="paper-author" href="https://www.languagesciences.cam.ac.uk/people/tiancheng-hu">Tiancheng Hu</a>,
          <a class="paper-author" href="https://sites.google.com/site/nhcollier/home">Nigel Collier</a>
        </p>
        <div class="metadata">
          <span class="venue">EMNLP Findings 2024</span>
          <span class="pub-refs">
            <a aria-label="181 citations on Google Scholar · Open arXiv · 2406.11657" class="pub-scholar" data-paper="2406.11657" href="https://arxiv.org/abs/2406.11657" title="181 citations on Google Scholar · Open arXiv"><svg aria-hidden="true" focusable="false" height="20" viewBox="0 0 24 24" width="20"><path d="M12 1 0 10.5l12 9.4z" fill="#4285f4"></path><path d="M12 1v18.9l12-9.4z" fill="#1967d2"></path><circle cx="12" cy="16.6" fill="#a0c3ff" r="6.9"></circle><path d="M5.1 16.6a6.9 6.9 0 0 1 13.8 0Z" fill="#76a7fa"></path></svg><span>181</span></a>
            <a aria-label="GitHub · dong-river/Personalized-Judge" class="pub-repo" href="https://github.com/dong-river/Personalized-Judge" title="GitHub · dong-river/Personalized-Judge"><i aria-hidden="true" class="fab fa-github"></i></a>
          </span>
        </div>
      </div>
    </article>

    <article class="publication" id="voi">
      <div class="record">
        <div class="topics">
          <button class="topic-tag" type="button" disabled aria-pressed="false" data-topic="collaboration" aria-label="Filter by Human–AI Collaboration">Human–AI Collaboration</button>
          <button class="topic-tag" type="button" disabled aria-pressed="false" data-topic="proactivity" aria-label="Filter by Proactivity">Proactivity</button>
          <button class="topic-tag" type="button" disabled aria-pressed="false" data-topic="agent" aria-label="Filter by Agent">Agent</button>
        </div>
        <h3><a href="https://aclanthology.org/2026.acl-long.1987/">Value of Information: A Framework for Human–Agent Communication<svg class="ref-icon" aria-hidden="true" focusable="false" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 18 18 6M6.5 6H18v11.5"/></svg></a></h3>
        <p class="authors">
          <a class="paper-author" href="https://dong-river.github.io/"><strong>Yijiang River Dong</strong></a>,
          <a class="paper-author" href="https://www.languagesciences.cam.ac.uk/people/tiancheng-hu">Tiancheng Hu</a>,
          <a class="paper-author" href="https://www.zackhui.com/">Zheng Hui</a>,
          <a class="paper-author" href="https://caiqizh.github.io/">Caiqi Zhang</a>,
          <a class="paper-author" href="https://sites.google.com/site/ivanvulic/">Ivan Vulić</a>,
          <a class="paper-author" href="https://www.mit.edu/~abobu/">Andreea Bobu</a>,
          <a class="paper-author" href="https://sites.google.com/site/nhcollier/home">Nigel Collier</a>
        </p>
        <div class="metadata">
          <span class="venue">ACL 2026 <span class="oral">(Oral)</span></span>
          <span class="pub-refs">
            <a aria-label="44 citations on Google Scholar · Open arXiv · 2601.06407" class="pub-scholar" data-paper="2601.06407" href="https://arxiv.org/abs/2601.06407" title="44 citations on Google Scholar · Open arXiv"><svg aria-hidden="true" focusable="false" height="20" viewBox="0 0 24 24" width="20"><path d="M12 1 0 10.5l12 9.4z" fill="#4285f4"></path><path d="M12 1v18.9l12-9.4z" fill="#1967d2"></path><circle cx="12" cy="16.6" fill="#a0c3ff" r="6.9"></circle><path d="M5.1 16.6a6.9 6.9 0 0 1 13.8 0Z" fill="#76a7fa"></path></svg><span>44</span></a>
            <a aria-label="GitHub · dong-river/VOI_communication" class="pub-repo" href="https://github.com/dong-river/VOI_communication" title="GitHub · dong-river/VOI_communication"><i aria-hidden="true" class="fab fa-github"></i></a>
          </span>
        </div>
      </div>
    </article>

    <article class="publication" id="undial">
      <div class="record">
        <div class="topics">
          <button class="topic-tag" type="button" disabled aria-pressed="false" data-topic="privacy" aria-label="Filter by Privacy">Privacy</button>
          <button class="topic-tag" type="button" disabled aria-pressed="false" data-topic="llm-training" aria-label="Filter by LLM Training">LLM Training</button>
        </div>
        <h3><a href="https://aclanthology.org/2025.naacl-long.444/">UNDIAL: Self-Distillation with Adjusted Logits for Robust Unlearning in Large Language Models<svg class="ref-icon" aria-hidden="true" focusable="false" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 18 18 6M6.5 6H18v11.5"/></svg></a></h3>
        <p class="authors">
          <a class="paper-author" href="https://dong-river.github.io/"><strong>Yijiang River Dong</strong></a>,
          <a class="paper-author" href="https://www.amazon.science/author/hongzhou-lin">Hongzhou Lin</a>,
          <a class="paper-author" href="https://misha.belkin-wang.org/">Mikhail Belkin</a>,
          <a class="paper-author" href="https://www.amazon.science/author/ramon-huerta">Ramon Huerta</a>,
          <a class="paper-author" href="https://sites.google.com/site/ivanvulic/">Ivan Vulić</a>
        </p>
        <div class="metadata">
          <span class="venue">NAACL 2025</span>
          <span class="pub-refs">
            <a aria-label="130 citations on Google Scholar · Open arXiv · 2402.10052" class="pub-scholar" data-paper="2402.10052" href="https://arxiv.org/abs/2402.10052" title="130 citations on Google Scholar · Open arXiv"><svg aria-hidden="true" focusable="false" height="20" viewBox="0 0 24 24" width="20"><path d="M12 1 0 10.5l12 9.4z" fill="#4285f4"></path><path d="M12 1v18.9l12-9.4z" fill="#1967d2"></path><circle cx="12" cy="16.6" fill="#a0c3ff" r="6.9"></circle><path d="M5.1 16.6a6.9 6.9 0 0 1 13.8 0Z" fill="#76a7fa"></path></svg><span>130</span></a>
            <a aria-label="GitHub · dong-river/LLM_unlearning" class="pub-repo" href="https://github.com/dong-river/LLM_unlearning" title="GitHub · dong-river/LLM_unlearning"><i aria-hidden="true" class="fab fa-github"></i></a>
          </span>
        </div>
      </div>
    </article>

    <article class="publication" id="memory">
      <div class="record">
        <div class="topics">
          <button class="topic-tag" type="button" disabled aria-pressed="false" data-topic="personalization" aria-label="Filter by Personalization">Personalization</button>
          <button class="topic-tag" type="button" disabled aria-pressed="false" data-topic="rlhf" aria-label="Filter by RLHF">RLHF</button>
          <button class="topic-tag" type="button" disabled aria-pressed="false" data-topic="human-study" aria-label="Filter by Human Study">Human Study</button>
        </div>
        <h3><a href="https://arxiv.org/abs/2610.31272">Memory-Aware Reward Modeling: Learning Human Preferences for LLM Memory Use<svg class="ref-icon" aria-hidden="true" focusable="false" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 18 18 6M6.5 6H18v11.5"/></svg></a></h3>
        <p class="authors">
          <a class="paper-author" href="https://dong-river.github.io/"><strong>Yijiang River Dong</strong></a>*,
          <a class="paper-author" href="https://zexuehe.github.io/">Zexue He</a>*,
          <a class="paper-author" href="https://www.gov.sot.tum.de/en/soc/team/yu/">Cheng Yu</a>*,
          <a class="paper-author" href="https://www.languagesciences.cam.ac.uk/people/tiancheng-hu">Tiancheng Hu</a>,
          <a class="paper-author" href="https://michryan.com/">Michael J. Ryan</a>,
          <a class="paper-author" href="https://janbatzner.github.io/">Jan Batzner</a>,
          <a class="paper-author" href="https://www.zackhui.com/">Zheng Hui</a>,
          <a class="paper-author" href="https://www.hbs.edu/faculty/profile/1460116">Shaolong Wu</a>,
          <a class="paper-author" href="https://civicmachines.com/">Orestis Papakyriakopoulos</a>,
          <a class="paper-author" href="https://digitaleconomy.stanford.edu/person/sandy-pentland/">Alex Pentland</a>,
          <a class="paper-author" href="https://sites.google.com/site/nhcollier/home">Nigel Collier</a>,
          <a class="paper-author" href="https://jiaxin-pei.github.io/">Jiaxin Pei</a>
        </p>
        <div class="metadata">
          <span class="venue">arXiv preprint, 2026</span>
          <span class="pub-refs">
            <a aria-label="1 citation on Google Scholar · Open arXiv · 2610.31272" class="pub-scholar" data-paper="2610.31272" href="https://arxiv.org/abs/2610.31272" title="1 citation on Google Scholar · Open arXiv"><svg aria-hidden="true" focusable="false" height="20" viewBox="0 0 24 24" width="20"><path d="M12 1 0 10.5l12 9.4z" fill="#4285f4"></path><path d="M12 1v18.9l12-9.4z" fill="#1967d2"></path><circle cx="12" cy="16.6" fill="#a0c3ff" r="6.9"></circle><path d="M5.1 16.6a6.9 6.9 0 0 1 13.8 0Z" fill="#76a7fa"></path></svg><span>1</span></a>
            <a aria-label="GitHub · dong-river/memory-aware-RM" class="pub-repo" href="https://github.com/dong-river/memory-aware-RM" title="GitHub · dong-river/memory-aware-RM"><i aria-hidden="true" class="fab fa-github"></i></a>
          </span>
        </div>
      </div>
    </article>

    <article class="publication" id="privacy-r1">
      <div class="record">
        <div class="topics">
          <button class="topic-tag" type="button" disabled aria-pressed="false" data-topic="privacy" aria-label="Filter by Privacy">Privacy</button>
          <button class="topic-tag" type="button" disabled aria-pressed="false" data-topic="reasoning" aria-label="Filter by Reasoning">Reasoning</button>
        </div>
        <h3><a href="https://aclanthology.org/2026.acl-long.2130/">Privacy-R1: Privacy-Aware Multi-LLM Agent Collaboration via Reinforcement Learning<svg class="ref-icon" aria-hidden="true" focusable="false" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 18 18 6M6.5 6H18v11.5"/></svg></a></h3>
        <p class="authors">
          <a class="paper-author" href="https://www.zackhui.com/">Zheng Hui</a>,
          <a class="paper-author" href="https://dong-river.github.io/"><strong>Yijiang River Dong</strong></a>,
          <a class="paper-author" href="https://aclanthology.org/people/sanhanat-sivapiromrat/">Sanhanat Sivapiromrat</a>,
          <a class="paper-author" href="https://eehsan.github.io/">Ehsan Shareghi</a>,
          <a class="paper-author" href="https://sites.google.com/site/nhcollier/home">Nigel Collier</a>
        </p>
        <div class="metadata">
          <span class="venue">ACL 2026</span>
          <span class="pub-refs">
            <a aria-label="19 citations on Google Scholar · Open arXiv · 2510.16054" class="pub-scholar" data-paper="2510.16054" href="https://arxiv.org/abs/2510.16054" title="19 citations on Google Scholar · Open arXiv"><svg aria-hidden="true" focusable="false" height="20" viewBox="0 0 24 24" width="20"><path d="M12 1 0 10.5l12 9.4z" fill="#4285f4"></path><path d="M12 1v18.9l12-9.4z" fill="#1967d2"></path><circle cx="12" cy="16.6" fill="#a0c3ff" r="6.9"></circle><path d="M5.1 16.6a6.9 6.9 0 0 1 13.8 0Z" fill="#76a7fa"></path></svg><span>19</span></a>
            <a aria-label="GitHub · zackhuiiiii/Privacy-R1" class="pub-repo" href="https://github.com/zackhuiiiii/Privacy-R1" title="GitHub · zackhuiiiii/Privacy-R1"><i aria-hidden="true" class="fab fa-github"></i></a>
          </span>
        </div>
      </div>
    </article>

    <article class="publication" id="trident">
      <div class="record">
        <div class="topics">
          <button class="topic-tag" type="button" disabled aria-pressed="false" data-topic="safety" aria-label="Filter by Safety">Safety</button>
          <button class="topic-tag" type="button" disabled aria-pressed="false" data-topic="benchmarks" aria-label="Filter by Benchmarks">Benchmarks</button>
        </div>
        <h3><a href="https://arxiv.org/abs/2507.21134">TRIDENT: Benchmarking LLM Safety in Finance, Medicine, and Law<svg class="ref-icon" aria-hidden="true" focusable="false" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 18 18 6M6.5 6H18v11.5"/></svg></a></h3>
        <p class="authors">
          <a class="paper-author" href="https://www.zackhui.com/">Zheng Hui</a>,
          <a class="paper-author" href="https://dong-river.github.io/"><strong>Yijiang River Dong</strong></a>,
          <a class="paper-author" href="https://eehsan.github.io/">Ehsan Shareghi</a>,
          <a class="paper-author" href="https://sites.google.com/site/nhcollier/home">Nigel Collier</a>
        </p>
        <div class="metadata">
          <span class="venue">COLM 2026</span>
          <span class="pub-refs">
            <a aria-label="35 citations on Google Scholar · Open arXiv · 2507.21134" class="pub-scholar" data-paper="2507.21134" href="https://arxiv.org/abs/2507.21134" title="35 citations on Google Scholar · Open arXiv"><svg aria-hidden="true" focusable="false" height="20" viewBox="0 0 24 24" width="20"><path d="M12 1 0 10.5l12 9.4z" fill="#4285f4"></path><path d="M12 1v18.9l12-9.4z" fill="#1967d2"></path><circle cx="12" cy="16.6" fill="#a0c3ff" r="6.9"></circle><path d="M5.1 16.6a6.9 6.9 0 0 1 13.8 0Z" fill="#76a7fa"></path></svg><span>35</span></a>
            <a aria-label="GitHub · zackhuiiiii/TRIDENT" class="pub-repo" href="https://github.com/zackhuiiiii/TRIDENT" title="GitHub · zackhuiiiii/TRIDENT"><i aria-hidden="true" class="fab fa-github"></i></a>
          </span>
        </div>
      </div>
    </article>
  </div>
  <a href="https://scholar.google.com/citations?user=NJS61NoAAAAJ" class="all-papers">All publications on Google Scholar<svg class="ref-icon" aria-hidden="true" focusable="false" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 18 18 6M6.5 6H18v11.5"/></svg></a>
</section>
