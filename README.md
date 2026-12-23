resume-matcher-ai/
├── src/matcher/
│   ├── init.py
│   ├── data_gen.py        
│   ├── taxonomy/          
│   ├── ranking/           
│   ├── safety/            
│   └── api/               
├── tests/
│   └── test_data_gen.py   
├── data/synthetic/        
├── requirements.txt
├── .env.example
└── README.md


## Sample Output (Verified)

```bash
$ python -m src.matcher.data_gen --seed 42
Done seed=42 -> data/synthetic/
Candidates: 300 | Jobs: 60 | Outcomes: 1200

$ pytest tests/test_data_gen.py -v
tests/test_data_gen.py::test_two_runs_seed_42_match_identically PASSED 
1 passed in 0.28s
