import csv
from pathlib import Path

from pywhispercpp.model import Segment
from pywhispercpp.utils import output_csv


def test_output_csv_round_trips_transcribed_punctuation(tmp_path):
    segments = [
        Segment(12, 345, 'She said "你好, world", then walked away.'),
        Segment(345, 456, 'A second\nline.'),
    ]

    written = Path(output_csv(segments, str(tmp_path / 'audio.wav')))

    assert written == tmp_path / 'audio.wav.csv'
    with written.open(encoding='utf-8', newline='') as stream:
        assert list(csv.reader(stream, skipinitialspace=True)) == [
            ['120', '3450', segments[0].text],
            ['3450', '4560', segments[1].text],
        ]
