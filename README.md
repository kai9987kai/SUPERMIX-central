# SUPERMIX-CENTRAL

**Owner:** Kai Piper (`kai9987kai`)  
**Shared Infrastructure:** `nexus-research>=0.1.0`  

## Scope
SUPERMIX-CENTRAL is the longitudinal research programme for:
- Machine-learning architectures & Mixture-of-Experts (MoE) routing
- Model training, continuation, grafting, and distillation
- Specialist model communication & continual learning
- Failure-guided learning (`SUPERMIX-ANTIPODE`) and evaluation

## Usage
```bash
pip install -e ../nexus_research
pip install -e .
nexus campaign create --programme supermix --tier smoke
nexus campaign start
```

## Scientific Limitations
CPU-first bounded experiments measure small-scale behaviour and do not establish large-scale GPU convergence without further replication.
