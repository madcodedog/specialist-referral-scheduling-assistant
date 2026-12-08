"""Expected/actual scenario evaluation and reproducible latency measurement."""
import json, platform, statistics, time, math
from dialogue import Assistant
SCENARIOS = {
 'UC01 Complete booking': [('Book cardiology REF-1001 central','Available:'),('confirm','DEMO-S1'),('status','DEMO-S1')],
 'UC02 Missing fields': [('I need a cardiologist','referral code'),('REF-1001','Which location'),('central','Available:'),('confirm','DEMO-S1')],
 'UC03 Alternatives': [('cardiology REF-1001 Whitefield','Alternatives:'),('Jayanagar','Available:'),('confirm','DEMO-S2')],
 'UC04 Correction': [('cardiology REF-1001 central','Bengaluru Central'),('change location to Jayanagar','Jayanagar'),('confirm','DEMO-S2')],
 'UC05 Review before confirmation': [('dermatologist REF-1002 Whitefield','Available:'),('status','No confirmed'),('show slots','Available:'),('confirm','DEMO-S3')],
 'TC06 Invalid referral': [('cardiology REF-9999 central','Invalid referral'),('confirm','No appointment'),('REF-1001','Available:')],
 'TC07 Unsupported specialty': [('oncology','Supported specialties'),('REF-1003','Which specialty'),('neurologist','Which location'),('Jayanagar','Available:')],
}
def run_scenario(turns):
    bot = Assistant(); records = []
    for message, expected in turns:
        actual = bot.respond(message)
        records.append({'input':message,'expected_contains':expected,'actual':actual,'pass':expected in actual})
    return records

def main():
    results = {}
    for name, turns in SCENARIOS.items():
        records = run_scenario(turns); results[name] = all(r['pass'] for r in records)
        print('\n'+name)
        for r in records: print(f"User: {r['input']}\nExpected: {r['expected_contains']}\nBot: {r['actual']}\nResult: {'PASS' if r['pass'] else 'FAIL'}")
    functional = [v for k,v in results.items() if k.startswith('UC')]
    timings = []
    for i in range(35):
        bot = Assistant()
        for message,_ in SCENARIOS['UC02 Missing fields']:
            start = time.perf_counter_ns(); bot.respond(message); ms = (time.perf_counter_ns()-start)/1e6
            if i>=5: timings.append(ms)
    metrics = {'python':platform.python_version(),'platform':platform.platform(),'scenarios_passed':sum(results.values()),'scenarios_total':len(results),'functional_task_success_percent':100*sum(functional)/len(functional),'warmup_conversations':5,'measured_conversations':30,'turns':len(timings),'batch_size':1,'mean_ms':round(statistics.mean(timings),4),'p95_ms':round(sorted(timings)[math.ceil(.95*len(timings))-1],4)}
    print('\nMetrics:',json.dumps(metrics,indent=2))
    return metrics
if __name__ == '__main__': main()
