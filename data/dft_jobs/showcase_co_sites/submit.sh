#!/usr/bin/env bash
#SBATCH -J frameflaw-showcase
#SBATCH --array=1-26
#SBATCH -o logs/%x_%A_%a.out

cd "$SLURM_SUBMIT_DIR"
./run_one.sh "$SLURM_ARRAY_TASK_ID"
