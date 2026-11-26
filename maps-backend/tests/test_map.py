import unittest

from routers.map import get_nodes, parse_bbox


class AsyncRecords:
    def __init__(self, records):
        self.records = records

    def __aiter__(self):
        self._iterator = iter(self.records)
        return self

    async def __anext__(self):
        try:
            return next(self._iterator)
        except StopIteration as error:
            raise StopAsyncIteration from error


class Record:
    def __init__(self, data):
        self._data = data

    def data(self):
        return self._data


class FakeSession:
    def __init__(self, records):
        self.records = records
        self.query = None
        self.parameters = None

    async def run(self, query, **parameters):
        self.query = query
        self.parameters = parameters
        return AsyncRecords(self.records)


class MapRouterTests(unittest.IsolatedAsyncioTestCase):
    def test_parse_bbox_returns_coordinates(self):
        self.assertEqual(parse_bbox("59.95,30.28,59.98,30.34"), (59.95, 30.28, 59.98, 30.34))

    async def test_get_nodes_returns_records_from_session(self):
        session = FakeSession([Record({"osmId": 1, "lat": 59.96, "lon": 30.31})])

        nodes = await get_nodes("59.95,30.28,59.98,30.34", session)

        self.assertEqual(nodes, [{"osmId": 1, "lat": 59.96, "lon": 30.31}])
        self.assertIn("MATCH (n:MapNode)", session.query)
        self.assertEqual(session.parameters["min_lat"], 59.95)
        self.assertEqual(session.parameters["max_lon"], 30.34)


if __name__ == "__main__":
    unittest.main()
