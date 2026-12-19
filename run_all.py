"""End-to-end: load data -> replicate Rogé (2026) -> figures."""
from src import make_figures, replicate_audit

if __name__ == "__main__":
    m, S12, S20, e_obs, e_sim = replicate_audit.main()  # also builds data/processed/*.csv
    make_figures.main(m, S12, S20, e_sim)
