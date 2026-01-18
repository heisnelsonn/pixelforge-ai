# PixelForge AI

PixelForge AI is a GPU-powered text-to-image generation application built using Stable Diffusion.
It demonstrates real-world AI inference using decentralized GPU compute provided by AIDP.

## Overview

The project allows users to generate images from text prompts in real time.
Image generation is computationally intensive and requires GPU acceleration
to achieve fast and reliable inference.

## Why GPU Compute Is Required

Stable Diffusion relies on large neural networks that perform millions of operations per image.
Running inference on CPU is slow and impractical, while GPU acceleration enables
high-throughput and low-latency image generation.

## AIDP Integration

All Stable Diffusion inference in PixelForge AI runs on GPU compute rented from the AIDP network.
This showcases how decentralized GPU infrastructure can support AI workloads
such as image generation, creative tooling, and production inference.

## Tech Stack

- Python
- PyTorch
- Stable Diffusion (Diffusers)
- Gradio
- AIDP GPU Compute

## How It Works

1. User enters a text prompt
2. The model runs inference using GPU acceleration
3. Generated images are returned in real time

## Demo

A short demo video is included showing:
- Live text-to-image generation
- GPU-powered inference
- AIDP compute usage

## Repository

This repository contains the full source code used to run Stable Diffusion inference
on decentralized GPU infrastructure.

## Running the App

1. Install dependencies:

2. Run the application:

GPU acceleration is automatically used when available.
