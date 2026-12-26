In 2014 a team of researchers released COCO, short for Common Objects in Context: photos of everyday scenes from Flickr, in which paid online workers outlined and named people, cars, chairs, bananas and more. The 2017 edition has about 886,000 outlined objects of 80 kinds in 123,000 photos. Three in ten of those objects are people. It became a common yardstick for object detection, the job of finding and naming the things in a picture: programs are trained on the larger part and scored on photos they have not seen.

![The COCO Explorer page, with an icon for each of the 80 kinds of object](screenshot.png)

*Screenshot of [the COCO Explorer](https://cocodataset.org/#explore), taken 26 Dec 2026.*

## What it's good for

- How well does a program find small, half-hidden things in a busy scene? By COCO's own size limits, 42% of the objects are small: they cover fewer than 1,024 pixels, the area of a 32 × 32 square.
- Does a program do worse on things it has rarely seen? The training photos have 257,253 people to learn from, but only 198 hair driers.

## Getting the data

- Hosted here, counts only: [the 12 kinds found in the most photos](data/most-common.csv), [all 80 kinds](data/objects.csv), [the licences of the photos](data/image-licences.csv) and [the training and validation sets](data/splits.csv).
- Labels, at the source: [2017 train/val annotations](http://images.cocodataset.org/annotations/annotations_trainval2017.zip) (a 253 MB zip of JSON files, 834 MB unpacked): outlines, boxes, five or so captions per photo, and body joints for people.
- Photos, at the source: [training](http://images.cocodataset.org/zips/train2017.zip) (118,287 photos, 19 GB) and [validation](http://images.cocodataset.org/zips/val2017.zip) (5,000 photos, 0.8 GB). To try things out, the validation photos are enough. Test photos, unlabelled photos, older editions and labels for backgrounds such as sky and grass are on the [download page](https://cocodataset.org/#download).
- Tools: the [COCO API](https://github.com/cocodataset/cocoapi) reads the files in Python, Matlab and Lua.
- Newer labels by other teams: [COCO-ReM](https://github.com/kdexd/coco-rem) (2024) redraws rough outlines and adds missed objects in the same photos, partly by software; [Sama-COCO](https://arxiv.org/abs/2311.02709) (2023) is another relabelling; [LVIS](https://www.lvisdataset.org/) names over 1,000 kinds of object in many of them.
- Licence for the labels: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), from the COCO Consortium.
- **The photos are not covered by it.** COCO's [terms](https://cocodataset.org/#termsofuse) say: “The COCO Consortium does not own the copyright of the images. Use of the images must abide by the Flickr Terms of Use.” Each photo keeps the licence its owner chose, and COCO lists it in the labels file. For 69% of the photos that licence bars commercial use. COCO says users accept full responsibility for how they use the photos.
- Credit: COCO Consortium, and the paper by Lin and others, [Microsoft COCO: Common Objects in Context](https://arxiv.org/abs/1405.0312) (2014). The counts are ours, made from COCO's labels.

## Caveats

- Our copy is a snapshot taken on 26 Dec 2026. We don't maintain it: go to the source for updates.
- We count only the photos whose labels are public. COCO's home page gives larger totals (330,000 photos, 1.5 million objects) for the whole collection, which has test photos, whose labels are kept back, and unlabelled ones.
- Not every object is labelled. Some were missed, and after 10 to 15 of a kind in one photo, the rest were marked together as a “crowd”. There are 10,498 of these crowd labels (`iscrowd` is 1). We leave them out of the object counts, as COCO's Explorer does.
- 1,069 photos have no object outlined (they still have captions).
- The rare kinds are too rare to score reliably: the validation photos have 9 toasters and 11 hair driers.
- The kinds are numbered 1 to 90 with gaps, not 1 to 80, because the paper's list of 91 was cut to 80.
- The photos show real, recognisable people. We host no photos and no links to single photos.
- The licences are the ones COCO recorded when it collected the photos. Owners may have changed or removed them since.
- The 2017 edition has the same labelled photos and the same object labels as the 2014 one, only divided differently. Don't train on one and test on the other.
- The source's download links start with `http://`; the same addresses with `https://` fail.
