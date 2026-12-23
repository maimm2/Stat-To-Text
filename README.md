# Stat-To-Text

##  About  
We present **Stat-to-Text**, a controlled task in which LLMs generate **quantified natural language inferences** (all, some, no, most) from statistical tables, and verify them with **LLM-generated Python checker code** executed against the table.  
This repository includes the notebooks, prompts, model outputs, generated code, and code results for four open-weight models: Llama 3.1 8B, Llama 70B, GPT-OSS-20B, and GPT-OSS-120B.


For more details, please see our paper:  
[**From Tables to Quantified Statements: Evaluating LLM Inference Generation through Executable Verification**](https://aclanthology.org/2026.inlg-long.19/)


## Pipeline  
-**Input:** 100 synthetic statistical tables (`tables/table_0.csv` … `table_99.csv`).  
-**Step 1, statements:** the model is prompted with a table and returns 20 natural-language statements about it (`b.LLM_Inferences`).  
-**Step 2, checking code:** the model is prompted with its statements and the table's header and returns a pandas script that tests each statement (`c.checking_statements`).  
-**Step 3, code results:** each generated script is run, and its TRUE/FALSE output is saved (`d.checking_statements_output`).  
-**Step 4, scoring:** TRUE and FALSE counts are tallied per table in `summary_scores.csv` (+2 per TRUE, −1 per FALSE).  
-The notebooks and prompts in `a.Inference_Code` are the ones used in the paper; only the model name differs between models of the same family.  
-Some tables have no output for GPT-OSS-20B (98 statement files, 87 checker scripts, 89 results), where generation or checker execution failed, as discussed in the paper.

## Directory Structure  
Each model has its own folder holding its notebook, model outputs, generated code, and code results. This would look like the following:

- tables/
  - table_0.csv … table_99.csv
- LLAMA-8-B/
  - a.Inference_Code/
    - Llama-3.1-8B-Instruct.ipynb
  - b.LLM_Inferences/
    - LLM_statements_table_0.txt
  - c.checking_statements/
    - python_code_table_0.py
  - d.checking_statements_output/
    - validation_llama_inferences_table_0.txt
    - summary_scores.csv
- LLAMA-70B/
- GPT-OSS-20B/
  - a.Inference_Code/
    - gpt-oss-20b.ipynb
  - …
- GPT-OSS-120B/


## Usage  
Install the requirements, set a Hugging Face token with access to the model, and run the notebook from inside its `a.Inference_Code/` folder:

```bash
pip install -r requirements.txt
export HF_TOKEN=your_token_here
cd LLAMA-8-B/a.Inference_Code
jupyter notebook Llama-3.1-8B-Instruct.ipynb
```

To re-run a single generated check from the repository root:

```bash
python LLAMA-8-B/c.checking_statements/python_code_table_0.py
```


## Citation  
Please use the following citation when referencing or using this resource:

**APA:**

> Mai Mohamed Eida, Gunjan Anand, Ayush Singh, and Aleksandre Maskharashvili. 2026. *From Tables to Quantified Statements: Evaluating LLM Inference Generation through Executable Verification*. In *Proceedings of the 19th International Natural Language Generation Conference: Long Papers*, pages 351–368, Utrecht, The Netherlands. Association for Computational Linguistics.  
> [https://aclanthology.org/2026.inlg-long.19/](https://aclanthology.org/2026.inlg-long.19/)

**BibTeX:**

```bibtex
@inproceedings{eida-etal-2026-tables,
    title     = "From Tables to Quantified Statements: Evaluating {LLM} Inference Generation through Executable Verification",
    author    = "Eida, Mai Mohamed  and Anand, Gunjan  and Singh, Ayush  and Maskharashvili, Aleksandre",
    editor    = "Chen, Guanyi  and Perez-Beltrachini, Laura  and van Miltenburg, Emiel",
    booktitle = "Proceedings of the 19th International Natural Language Generation Conference: Long Papers",
    month     = oct,
    year      = "2026",
    address   = "Utrecht, The Netherlands",
    publisher = "Association for Computational Linguistics",
    url       = "https://aclanthology.org/2026.inlg-long.19/",
    pages     = "351--368",
    ISBN      = "979-8-89176-498-9"
}
```


## License  
This project is released under the [MIT License](LICENSE).
