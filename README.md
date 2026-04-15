# FONT NORMALIZATION BENCHMARK

A benchmark created for Font Normalization as part of the CSC 591 course.

This benchmark will evaluate how well an LLM pick a font for a user from a certain linguistic group which is closest to the user's perception of size.

It will be evaluated on its ability to understand user's perception of size with and without data that explains the different font attributes measurements and a linguistic group's relative importance for these attributes.

_How to run?_

`benchtool run -r ollama -m llama3 .`
