<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/night-shift.png">
  <img width="100%" src="./assets/night-shift.gif" alt="Ronit Mehta — embedded systems, edge AI and machine learning. A cat watches the train cross a moonlit city.">
</picture>

<picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/board.png"><img src="./assets/board.gif" width="128" alt="A tiny single-board computer with blinking LEDs and a cat on the processor." align="right"></picture>

I love building **embedded systems** and experimenting with **edge AI** on **single-board computers**.

What happens if a board goes to sleep while its modem is still waking up? On the nRF93M1, the modem can keep drawing power. [Here’s the fix I proposed for Zephyr](https://github.com/zephyrproject-rtos/zephyr/pull/129405).

## Projects

<table>
<tr>
  <td width="50%" valign="top">
    <a href="https://github.com/RonitMehta08/CAPSTONE-PROJECT"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/care.png"><img src="./assets/care.gif" width="100%" alt="A delivery rider crosses the city at sunset."></picture></a>
    <h3><a href="https://github.com/RonitMehta08/CAPSTONE-PROJECT">Care Copilot</a></h3>
    <p>In my delivery support demo, an order arrives <strong>104 minutes late</strong>. A model flags it for review, then a separate policy determines the ₹100 credit.</p>
    <a href="https://github.com/RonitMehta08/CAPSTONE-PROJECT/blob/main/docs/monitoring.md#why-ord000266-enters-the-review-queue">Trace the decision →</a>
  </td>
  <td width="50%" valign="top">
    <a href="https://github.com/RonitMehta08/ToneScope"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/tone.png"><img src="./assets/tone.gif" width="100%" alt="Two speech bubbles above a moving waveform."></picture></a>
    <h3><a href="https://github.com/RonitMehta08/ToneScope">ToneScope</a></h3>
    <p>“Yeah it’s going... great. We’ve only missed three deadlines so far.” I built ToneScope to catch sarcasm like this and show how the mood of a chat changes <strong>speaker by speaker</strong>.</p>
    <a href="https://github.com/RonitMehta08/ToneScope/blob/d22b1d2ca3dcbe0124aecd3f400b8462cc12343c/app/streamlit_app.py#L302-L326">Read the sample chat →</a>
  </td>
</tr>
<tr>
  <td width="50%" valign="top">
    <a href="https://github.com/RonitMehta08/praman"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/praman.png"><img src="./assets/praman.gif" width="100%" alt="A shield lights up between network switches."></picture></a>
    <h3><a href="https://github.com/RonitMehta08/praman">PRAMAN</a></h3>
    <p>My offline network audit tool checks router and switch settings against <strong>454 rules</strong>. If it can’t verify a setting, it marks it as unchecked and keeps it out of the score.</p>
    <a href="https://github.com/RonitMehta08/praman/blob/main/docs/adr/0002-notchecked-excluded-from-score.md">See how scoring works →</a>
  </td>
  <td width="50%" valign="top">
    <a href="https://github.com/RonitMehta08/rad"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/rad.png"><img src="./assets/rad.gif" width="100%" alt="An MRI scanner with a moving patient table."></picture></a>
    <h3><a href="https://github.com/RonitMehta08/rad">RadQueue AI</a></h3>
    <p>I built the scheduling simulator and dashboard for this team project. In our simulation, adding one MRI scanner cut the average wait from <strong>32 to 18 minutes</strong>.</p>
    <a href="https://github.com/RonitMehta08/rad/blob/main/reports/final_report.md#4-what-if-scenarios-radqueue-ai-policy">Compare scenarios →</a>
  </td>
</tr>
<tr>
  <td width="50%" valign="top">
    <a href="https://github.com/RonitMehta08/HaqSetu"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/bridge.png"><img src="./assets/bridge.gif" width="100%" alt="A train crosses a suspension bridge at sunset."></picture></a>
    <h3><a href="https://github.com/RonitMehta08/HaqSetu">HaqSetu</a></h3>
    <p>I built a guide to <strong>25 Indian benefit schemes</strong> in Hindi and English. Each potential match links to an official source and shows which details could change the result.</p>
    <a href="https://github.com/RonitMehta08/HaqSetu/blob/main/reports/evaluation-results.md">Explore the test cases →</a>
  </td>
  <td width="50%" valign="top">
    <a href="https://github.com/RonitMehta08/salestore_analysis"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/sales.png"><img src="./assets/sales.gif" width="100%" alt="A chart changes in the window of a night market."></picture></a>
    <h3><a href="https://github.com/RonitMehta08/salestore_analysis">Superstore analysis</a></h3>
    <p>My simulated store had a 19.3% profit margin, yet <strong>1,889 of 9,994 orders</strong> lost money. I used ten charts to explore discounts, customer groups and profit.</p>
    <a href="https://github.com/RonitMehta08/salestore_analysis/blob/main/salesstore_analysis%20%282%29.ipynb">Open the notebook →</a>
  </td>
</tr>
</table>

## <picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/shell.png"><img src="./assets/shell.gif" width="28" alt="" align="absmiddle"></picture> Tools I use

<table>
  <tr><td><strong>Embedded &amp; robotics</strong></td><td><code>C</code> <code>C++</code> <code>Zephyr</code> <code>ROS 2</code></td></tr>
  <tr><td><strong>Machine learning</strong></td><td><code>Python</code> <code>PyTorch</code> <code>Transformers</code> <code>scikit-learn</code> <code>LightGBM</code></td></tr>
  <tr><td><strong>Data &amp; simulation</strong></td><td><code>pandas</code> <code>NumPy</code> <code>SciPy</code> <code>SimPy</code> <code>Plotly</code></td></tr>
  <tr><td><strong>Apps &amp; APIs</strong></td><td><code>FastAPI</code> <code>Streamlit</code> <code>JavaScript</code> <code>SQLite</code> <code>Docker</code></td></tr>
</table>

## Open source

<img src="./assets/sensor.png" width="24" align="absmiddle" alt=""> &nbsp; **[ros2_control](https://github.com/ros-controls/ros2_control/pull/3908)** &nbsp; I changed unread sensor fields to report `NaN` so a missing reading can’t pass for zero.

<img src="./assets/pages.png" width="24" align="absmiddle" alt=""> &nbsp; **[libppd](https://github.com/OpenPrinting/libppd/pull/152)** &nbsp; I wrote a test that catches a two-up print layout applied twice. It runs without a printer.

<img src="./assets/status.png" width="24" align="absmiddle" alt=""> &nbsp; **[system-config-printer](https://github.com/OpenPrinting/system-config-printer/pull/500)** &nbsp; I fixed a “Printer error” that appeared while a job was finishing normally.

[All merged pull requests →](https://github.com/search?q=is%3Apr+is%3Amerged+author%3ARonitMehta08&type=pullrequests)

---

<p align="center">
  <strong>Behind the pixels</strong><br>
  <a href="./skyline.py">Moonlit railway</a> &nbsp; · &nbsp; <a href="./board.py">Tiny computer</a> &nbsp; · &nbsp; <a href="./gallery.py">Project animations</a>
</p>
