# FONT SIZE NORMALIZATION BENCHMARK

A benchmark created for Font Size Normalization as part of the CSC 591 course.

Font Size Normalization is the process to match the "physical" size of two different fonts so they look the same to human eye regardless of different "CSS Pixel" size.

This benchmark will evaluate how well an LLM pick a font for a user from a certain linguistic group which is closest to the user's perception of size.

It will be evaluated on its ability to understand user's perception of size with and without data that explains the different font attributes measurements and a linguistic group's relative importance for these attributes.

Having the LLM answer the question without datasets will help us understand if the LLM can interpret the differences in font attributes among different fonts and if it can understand the effect of script differences on a user's perception.

## Requirements

Download the benchtools library and use it as CLI, if benchtools is updated then do:

`git pull`
`pip install .`

_How to run?_

`benchtool run -r ollama -m llama3 .`

To score the benchmark and save it in csv:
`benchtool score . --csv`

To run the benchmark with multiple models:
`benchtool run . --runner-file multiple_models.yml`
