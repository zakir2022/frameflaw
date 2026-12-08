#!/usr/bin/env bash
#SBATCH -J frameflaw-ketoenamine
#SBATCH --array=1-8
#SBATCH -o logs/%x_%A_%a.out

cd "$SLURM_SUBMIT_DIR"
./run_one.sh "$SLURM_ARRAY_TASK_ID"
