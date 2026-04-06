# SpeakEasy Datasets

These are public datasets that were used in training.

Some have been cleaned, pruned, reformatted or otherwise transmogrified to simplify working with them downstream.

There are numerous spelling and consistency issues in the datasets themselves - many preexisting.

Our datasets are not large enough to really benefit from fancy formats, so jsonl is often the best option. Treating jsonl as "csv++" where there are no escaping issues and minimal document structures is productive.

For historical reasons some of this data was collected based on the idea that dialog has structured turns and the previous turns are useful context when trying to predict responses. However, this model makes no use of that and considers each statement as single correction shot.
