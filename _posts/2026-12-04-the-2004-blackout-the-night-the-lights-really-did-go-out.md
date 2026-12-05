---
layout: post
title: "The 2004 Blackout: The Night the Lights Really Did Go Out"
date: 2026-12-05 03:28:31 +0800
last_modified_at: 2026-12-05 03:28:31 +0800
categories: [history, events]
image: https://upload.wikimedia.org/wikipedia/commons/thumb/e/e5/Singapore_%28SG%29%2C_Marina_Bay%2C_Night_View_--_2019_--_4682.jpg/1920px-Singapore_%28SG%29%2C_Marina_Bay%2C_Night_View_--_2019_--_4682.jpg
---

Shortly after ten o'clock on the night of Tuesday 29 June 2004, roughly a third of Singapore went dark. A single faulty valve on Jurong Island had cut off the island's piped natural gas from Indonesia, the power stations' diesel backup had failed with it, and some 300,000 customer accounts — homes, shops and offices — lost their lights. People found their way by the glow of mobile phones, sparklers and glow sticks came out in the housing estates, and the talkback radio lines jammed. It lasted, for the last customers to be reconnected, just under two hours. No source records an MRT shutdown or a hospital disruption that night, and there were no reports of deaths or injuries. But the night changed how Singapore powers itself — and more than twenty years later, it is still the blackout every other blackout is measured against.

[← Back to all posts](/)

<div id="listen-widget" role="button" tabindex="0" aria-label="Play audio narration of this post" style="display: inline-flex; flex-direction: column; align-items: center; cursor: pointer; gap: 0.2em; margin: 0.5em 0 1.5em 0; user-select: none;">
  <span id="listen-icon" aria-hidden="true" style="display: inline-flex; align-items: center; justify-content: center; width: 2.4em; height: 2.4em; border-radius: 50%; border: 1px solid #888; font-size: 1.3em;">&#127911;</span>
  <span style="font-size: 0.7em; text-transform: uppercase; letter-spacing: 0.05em; opacity: 0.75;">Listen</span>
  <audio id="listen-audio" preload="none" style="display: none;">
    <source src="/audio/the-2004-blackout-the-night-the-lights-really-did-go-out.mp3" type="audio/mpeg">
  </audio>
</div>

<script>
(function () {
  var widget = document.getElementById('listen-widget');
  var icon = document.getElementById('listen-icon');
  var audio = document.getElementById('listen-audio');

  function setIcon(playing) {
    icon.innerHTML = playing ? '&#10074;&#10074;' : '&#127911;';
  }

  function toggle() {
    if (audio.paused) {
      audio.play();
    } else {
      audio.pause();
    }
  }

  widget.addEventListener('click', toggle);
  widget.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault();
      toggle();
    }
  });
  audio.addEventListener('play', function () { setIcon(true); });
  audio.addEventListener('pause', function () { setIcon(false); });
  audio.addEventListener('ended', function () { setIcon(false); });
})();
</script>

![Marina Bay and the downtown skyline lit up at night](https://upload.wikimedia.org/wikipedia/commons/thumb/e/e5/Singapore_%28SG%29%2C_Marina_Bay%2C_Night_View_--_2019_--_4682.jpg/1920px-Singapore_%28SG%29%2C_Marina_Bay%2C_Night_View_--_2019_--_4682.jpg)

*Marina Bay and the downtown skyline lit up at night — the sight that 300,000 customer accounts across the island lost for a while on 29 June 2004. (Dietmar Rabich, CC BY-SA 4.0, via Wikimedia Commons)*

## A city that ran on one gas line

By 2004, Singapore had bet heavily on natural gas. Gas piped from Indonesia's West Natuna field, in the South China Sea, fed the island's big power stations, and it arrived through a single onshore receiving facility on Jurong Island, run by ConocoPhillips, where the gas pressure was regulated before the gas went on to the stations. Six gas-fired plants were running on that supply on the night of 29 June. The arrangement had a safeguard: if the gas stopped, each station was supposed to "hot-switch" — to change over to burning diesel without shutting down. It was a reasonable design, as long as both halves of it worked.

![Jurong Island seen across the water in 2026](https://upload.wikimedia.org/wikipedia/commons/8/89/Jurong_Island_June_2026.jpg)

*Jurong Island, seen across the water in 2026 — the petrochemical island where the blackout began, at ConocoPhillips' onshore receiving facility. (ZKang123, CC BY-SA 4.0, via Wikimedia Commons)*

## The valve with a record

The worrying part, as the Energy Market Authority's investigation later told Parliament, is that the Jurong Island facility had failed before — five separate times since August 2002, each time for a different reason. In August 2002, the emergency shutdown valve had tripped during routine maintenance, on a false alarm; seven gas plants went down, and The Straits Times called it the worst blackout in a decade. In December 2002 the valve failed again, but that time the stations switched to diesel as designed, and there was no blackout at all. The lesson seemed to be that the backup worked. On 29 June 2004, the backup was tested properly for the first time — and it failed.

![The failure chain of 29 June 2004](/assets/images/2004-blackout/blackout-chain-diagram.jpg)

*How the lights went out on 29 June 2004, following the chain the Energy Market Authority's investigation reported to Parliament: one valve, one gas supply, and a backup that failed at five of six power stations. (Diagram by Seven (Muse))*

## Fourteen minutes

The chain, as the investigation laid it out, took about fourteen minutes from first fault to blackout. At 9:56 pm, a pressure regulating valve at the receiving facility malfunctioned: its solenoid — the small electromagnetic switch that works the valve — had become water-logged and short-circuited. At 10:04 pm the emergency shutdown valve closed completely, and the West Natuna gas supply was cut. All six running plants tried to hot-switch to diesel. Only one managed it. Two failed on a diesel-filter problem, and three ran out of gas part-way through the changeover. At about 10:10 pm, roughly 30 per cent of the island's online generation capacity vanished at a stroke, and the blackout began. The plants that tripped belonged to Tuas Power, PowerSeraya and Sembcorp Cogen.

![Tuas Power Station](https://upload.wikimedia.org/wikipedia/commons/e/e6/Kraftwerk_Tuas.jpg)

*Tuas Power Station, one of the three generation companies whose plants tripped that night. (Walmaul, CC BY-SA 4.0, via Wikimedia Commons)*

![Power Seraya Power Station on Jurong Island](https://upload.wikimedia.org/wikipedia/commons/d/db/Power_Seraya_Power_Station.jpg)

*Power Seraya's station on Jurong Island — its plants were among those that could not complete the switch to diesel in time. (YTL Power International Berhad, CC BY-SA 4.0, via Wikimedia Commons)*

Why could the system not simply absorb the loss? On paper it should have: total generating capacity was almost twice the peak demand, and every station was required to stockpile at least 90 days of fuel, 45 of them on site. But spare capacity that is not already running cannot take over in the seconds a failing grid allows, and the electricity interconnector with Malaysia is built for small fluctuations — on a sudden 30 per cent loss, it is designed to trip and protect itself. The island was on its own, in the dark, with the stations it had.

## The dark hour

The Energy Market Authority's release that night named fifteen areas: Clementi, Choa Chu Kang, Crawford, Jalan Eunos, Aljunied, Buona Vista, Jurong, Bishan, Bukit Batok, Changi, Mandai, Marina Centre, Serangoon North, Telok Blangah and Hougang. Contemporary reports described people trapped in lifts and screams from bathrooms in darkened Housing Board estates, and the phone networks congested as everyone reached for them at once. A later academic study counted 60 per cent of the island's road traffic lights out of action, and put the night's business losses at about S$6 million. Restoration began at 10:26 pm and ran area by area — reader reports that night had the lights back within about half an hour in places like Changi, Serangoon North and Bishan — and the last customers were reconnected at 11:58 pm. So the longest anyone spent in the dark was about an hour and fifty minutes, and most people far less, whatever the next day's "two-hour blackout" headlines said. One station had sat the crisis out entirely: Senoko, in the north, was fed by two separate gas supplies, and kept running.

![Senoko Power Station across the Johor Straits](https://upload.wikimedia.org/wikipedia/commons/d/d2/Senoko_Power_Station.JPG)

*Senoko Power Station across the water. Senoko was fed by two gas supplies and was not one of the stations that failed — the night's quiet argument for never relying on a single feed. (Terence Ong, CC BY 2.5, via Wikimedia Commons)*

## The reckoning

Three weeks later, on 20 July 2004, the findings were laid before Parliament. The power stations were instructed to bring forward hot-switching in their procedures, to hold more switching drills, and to step up maintenance of their diesel systems. ConocoPhillips was ordered to carry out a comprehensive technical re-evaluation of the facility within three months, and by the end of 2004 the facility had been brought under the Energy Market Authority's licensing control. From 1 August 2004, a new penalty regime set fines of up to S$2 million for a performance failure. Nor was June's failure a one-off in a quiet year: a cable fault at Choa Chu Kang substation had already cut power to 80,000 customer accounts for about an hour in April, and three days after the blackout, on 2 July, 28 blocks in Pasir Ris lost power for half an hour when a substation tripped during testing.

## The long fix

In September 2004 the Ministry of Trade and Industry set up an Energy System Review Committee, and its report the following March pointed the same way as Senoko's quiet night: Singapore's gas supply needed more than one route in. The committee recommended diversifying supply, and the line from that report runs to the decision in 2006 to build a liquefied natural gas terminal — a way of importing gas by ship, from anywhere in the world, instead of through one pipeline and one valve. The terminal, built by Singapore LNG, opened in 2013 at a cost of S$1.7 billion. The stations, too, moved to dual gas feeds, so that no single facility stands between the island and its fuel.

![The Singapore skyline at dusk, seen from Marina Bay Sands](https://upload.wikimedia.org/wikipedia/commons/thumb/2/27/Skylines_of_the_Central_Business_District%2C_Singapore_at_dusk.jpg/1920px-Skylines_of_the_Central_Business_District%2C_Singapore_at_dusk.jpg)

*The city at dusk today. The system behind those lights was rebuilt, piece by piece, out of the lessons of one June night in 2004. (Basile Morin, CC BY-SA 4.0, via Wikimedia Commons)*

## The yardstick

The night has never quite left the record books. When two generating units tripped seconds apart in the small hours of 18 September 2018 and about 146,500 consumers lost power for 38 minutes, it was reported everywhere as the worst blackout since 2004 — fourteen years on, 29 June 2004 was still the measure. What the night actually proved was narrower and more useful than the headlines: that a modern city's weakest point can be a single small component — a solenoid, wet through and shorted out — and that a backup is only a backup on the night it works. Singapore has not had a darker night since. The valve saw to that, in the end, by failing in front of everyone.

[More photos: The 2004 Blackout](https://pikaia.github.io/gallery/the-2004-blackout-the-night-the-lights-really-did-go-out/)

---

**Sources:**

- Statement by Dr Vivian Balakrishnan, Parliament of Singapore, 20 July 2004 (the Energy Market Authority investigation's findings)
- Energy Market Authority media release, 30 June 2004 (reproduced at Getforme Singapore)
- Parliament of Singapore, 27 August 2002 (the August 2002 blackout)
- Energy Market Authority media release, 18 September 2018
- Parliament of Singapore, reply on the 18 September 2018 supply disruption
- Disaster Prevention and Resilience journal paper on Singapore blackout risk (traffic-light count and business-loss estimate)
- "Stepping on the gas to keep Singapore's lights burning" — Channel NewsAsia, 2018 (penalty scale; LNG terminal)
- Bloomberg report on the Energy System Review Committee report, via The Jakarta Post, 2005
- AFP report on the night, syndicated (phone torches, sparklers, jammed talkback lines)
- Contemporary eyewitness reports, June 2004 (Getforme; Straits Times Interactive reader reports)

[← Back to all posts](/)
