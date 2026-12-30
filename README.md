# Trial Recruitment Forecast

**Is this trial going to finish on time?**

Say a trial needs 300 patients by the end of June and 14 hospitals are recruiting. Some are flying and some have found 2 people in 10 months. Everybody in the meeting wants to know the same thing, are we going to make it, and if we are not, what do we do about it. So I built a dashboard that answers that.

[Open it here](https://maryclovers.github.io/trial-recruitment/). It runs Python inside your browser, so give it up to a minute the first time.

For this trial the answer is no. It has 127 patients, it will most likely finish in the middle of November 2027, and the chance of making June is under 1%. Only 5 of the 14 hospitals are recruiting as fast as they would need to. If you move the slider you can see what it would take to fix it, and it is about 15 extra hospitals to have a fair chance, which is a lot, and honestly that is useful to know in December and useless in May.

The trial, the hospitals and the weekly numbers are made up. The countries at the bottom are real, from the public register.

## How I worked out the date

The easy way is to take the average so far and draw a straight line. The problem is that a hospital with 2 patients in 10 weeks might be slow, or it might just have had a bad 10 weeks, and a straight line cannot tell you which.

So each hospital gets pulled towards what hospitals in this trial are usually like, and the newer it is, the harder it gets pulled, because I know less about it. Then I run the rest of the trial 4,000 times and look at when it finishes. The best and worst case are the dates that 8 runs in 10 land between. In stats words that is a gamma prior on a Poisson rate.

I did not want to just trust that range, so I made 300 trials where I already knew the real finish date and checked. The date was inside the range 88% of the time and it was supposed to be 80%, so it is a little bit cautious. The middle guess was usually out by 1 week. Those trials follow the same rules as my forecast though, and a real one will do things I have not allowed for, like everybody going on holiday in August.

## Where to open next

This part uses 174 real phase 3 Alzheimer's trials from ClinicalTrials.gov. I looked for countries with plenty of hospitals that have done a trial like this before, and not many trials fighting over their patients right now.

Russia came second on that list. The numbers were right and the answer was still no, because the register does not know there is a war on. So there is a box for leaving countries out, and Russia and Ukraine start in it. The register also does not say how many patients each country actually recruited, how long approval takes or what it costs, so this gives you a list to talk about in the meeting.

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
python check_forecast.py       # the 300 trials
python -m pytest
```

`forecast.py` has the maths and `app.py` is the page. `get_register.py` downloads the register again, so those numbers will move.

Built by Clovers Akitoye. Register data from [ClinicalTrials.gov](https://clinicaltrials.gov), downloaded 30 December 2026.
