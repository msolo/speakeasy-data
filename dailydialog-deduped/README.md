# DailyDialog

This data set seemingly lacks an obvious home page.

The original dataset was downloaded from http://yanran.li/files/ijcnlp_dailydialog.zip but this domain has disappeared or been hijacked.

Even the data set on Huggingface looks broken https://huggingface.co/datasets/li2017dailydialog/daily_dialog because it internally relies on the URL above.

The files in dailydialog represent the original contents of the zip archive, including the `readme.txt` file which offers some extra explanation.

The dailydialog_deduplications.csv file came from the SpeakFaster code at some point, but I cannot find a canonical link to point to any longer. This removes entries ~300 entries that were duplicated and ended up smeared across test and training.

Internally the files are spelled "dialogue", but it seems like this data set is generally referred to as "dailydialog".

Run correct-dailydialog.py to regenerate the master dataset in our turn-based format.

> NOTE: A lot of the data here is normalized in a strange weay. There is a lot of smart quote noise as well as extra spaces around punctuation. For instance, "it ' s" and "That ' s" appear very often. Code in the module attempts to restore this to English norms.
