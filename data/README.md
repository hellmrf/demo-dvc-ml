# 20 Newsgroups

_Text from [20 Newsgroups data set](http://qwone.com/~jason/20Newsgroups/)_.

## The 20 Newsgroups data set

The 20 Newsgroups data set is a collection of approximately 20,000 newsgroup documents, partitioned (nearly) evenly across 20 different newsgroups. To the best of my knowledge, it was originally collected by Ken Lang, probably for his *Newsweeder: Learning to filter netnews* paper, though he does not explicitly mention this collection. The 20 newsgroups collection has become a popular data set for experiments in text applications of machine learning techniques, such as text classification and text clustering.

## Organization

The data is organized into 20 different newsgroups, each corresponding to a different topic. Some of the newsgroups are very closely related to each other (e.g. **comp.sys.ibm.pc.hardware / comp.sys.mac.hardware**), while others are highly unrelated (e.g **misc.forsale / soc.religion.christian**). Here is a list of the 20 newsgroups, partitioned (more or less) according to subject matter:

| Category 1               | Category 2         | Category 3             |
| ------------------------ | ------------------ | ---------------------- |
| comp.graphics            | rec.autos          | sci.crypt              |
| comp.os.ms-windows.misc  | rec.motorcycles    | sci.electronics        |
| comp.sys.ibm.pc.hardware | rec.sport.baseball | sci.med                |
| comp.sys.mac.hardware    | rec.sport.hockey   | sci.space              |
| comp.windows.x           | misc.forsale       | talk.politics.misc     |
|                          | talk.politics.guns | talk.politics.mideast  |
|                          | talk.religion.misc | alt.atheism            |
|                          |                    | soc.religion.christian |

## Data

The data available here are in `.tar.gz` bundles. You will need [tar](http://www.gnu.org/software/tar/tar.html) and [gunzip](http://www.gnu.org/software/gzip/gzip.html) to open them. Each subdirectory in the bundle represents a newsgroup; each file in a subdirectory is the text of some newsgroup document that was posted to that newsgroup.

Below are three versions of the data set:

- [20news-19997.tar.gz](20news-19997.tar.gz) - Original 20 Newsgroups data set
- [20news-bydate.tar.gz](20news-bydate.tar.gz) - 20 Newsgroups sorted by date; duplicates and some headers removed (18846 documents)
- [20news-18828.tar.gz](20news-18828.tar.gz) - 20 Newsgroups; duplicates removed, only "From" and "Subject" headers (18828 documents)

I recommend the "bydate" version since cross-experiment comparison is easier (no randomness in train/test set selection), newsgroup-identifying information has been removed, and it's more realistic because the train and test sets are separated in time.
