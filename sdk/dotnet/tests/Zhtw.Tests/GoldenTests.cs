using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text.Json;
using Xunit;

namespace Zhtw.Tests
{
    public class GoldenTests
    {
        private static readonly JsonDocument _golden;
        private static readonly JsonDocument _conformance;
        private static readonly JsonDocument _jsonAdapter;

        static GoldenTests()
        {
            // Navigate from bin output to sdk/data/golden-test.json
            string dir = AppDomain.CurrentDomain.BaseDirectory;
            string path = Path.GetFullPath(Path.Combine(dir, "..", "..", "..", "..", "..", "..", "data", "golden-test.json"));
            string json = File.ReadAllText(path);
            _golden = JsonDocument.Parse(json);
            string conformancePath = Path.GetFullPath(Path.Combine(dir, "..", "..", "..", "..", "..", "..", "data", "conformance-v1.json"));
            _conformance = JsonDocument.Parse(File.ReadAllText(conformancePath));
            string adapterPath = Path.GetFullPath(Path.Combine(dir, "..", "..", "..", "..", "..", "..", "data", "json-adapter-golden.json"));
            _jsonAdapter = JsonDocument.Parse(File.ReadAllText(adapterPath));
        }

        [Fact]
        public void ApprovedConformance()
        {
            foreach (var tc in _conformance.RootElement.GetProperty("convert").EnumerateArray())
            {
                var conv = BuildConverter(tc);
                var first = conv.Convert(tc.GetProperty("input").GetString());
                Assert.Equal(tc.GetProperty("expected").GetString(), first);
                if (tc.TryGetProperty("repeat_stable", out var repeat) && repeat.GetBoolean())
                {
                    var second = conv.Convert(first);
                    Assert.True(second == first,
                        $"{tc.GetProperty("id").GetString()} second pass: expected '{first}', got '{second}'");
                }
            }
        }

        private static Converter BuildConverter(JsonElement testCase)
        {
            var builder = new ConverterBuilder();

            var sourcesArr = testCase.GetProperty("sources");
            var sources = new List<Source>();
            foreach (var s in sourcesArr.EnumerateArray())
            {
                switch (s.GetString())
                {
                    case "cn": sources.Add(Source.Cn); break;
                    case "hk": sources.Add(Source.Hk); break;
                }
            }
            builder.Sources(sources.ToArray());

            if (testCase.TryGetProperty("ambiguity_mode", out var modeEl))
            {
                switch (modeEl.GetString())
                {
                    case "balanced": builder.AmbiguityMode(AmbiguityMode.Balanced); break;
                    case "strict": builder.AmbiguityMode(AmbiguityMode.Strict); break;
                }
            }

            return builder.Build();
        }

        [Fact]
        public void ConvertGolden()
        {
            foreach (var tc in _golden.RootElement.GetProperty("convert").EnumerateArray())
            {
                string input = tc.GetProperty("input").GetString();
                string expected = tc.GetProperty("expected").GetString();
                var conv = BuildConverter(tc);

                string actual = conv.Convert(input);
                Assert.True(actual == expected,
                    $"Convert(\"{input}\"): expected \"{expected}\", got \"{actual}\"");
            }
        }

        [Fact]
        public void CheckGolden()
        {
            foreach (var tc in _golden.RootElement.GetProperty("check").EnumerateArray())
            {
                string input = tc.GetProperty("input").GetString();
                var conv = BuildConverter(tc);
                var actual = conv.Check(input);

                var expectedArr = tc.GetProperty("expected_matches").EnumerateArray().ToList();
                Assert.True(actual.Count == expectedArr.Count,
                    $"Check(\"{input}\"): expected {expectedArr.Count} matches, got {actual.Count}");

                for (int i = 0; i < expectedArr.Count; i++)
                {
                    var e = expectedArr[i];
                    int eStart = e.GetProperty("start").GetInt32();
                    int eEnd = e.GetProperty("end").GetInt32();
                    string eSource = e.GetProperty("source").GetString();
                    string eTarget = e.GetProperty("target").GetString();

                    Assert.True(actual[i].Start == eStart,
                        $"Check(\"{input}\")[{i}].Start: expected {eStart}, got {actual[i].Start}");
                    Assert.True(actual[i].End == eEnd,
                        $"Check(\"{input}\")[{i}].End: expected {eEnd}, got {actual[i].End}");
                    Assert.True(actual[i].Source == eSource,
                        $"Check(\"{input}\")[{i}].Source: expected \"{eSource}\", got \"{actual[i].Source}\"");
                    Assert.True(actual[i].Target == eTarget,
                        $"Check(\"{input}\")[{i}].Target: expected \"{eTarget}\", got \"{actual[i].Target}\"");
                }
            }
        }

        [Fact]
        public void LookupGolden()
        {
            foreach (var tc in _golden.RootElement.GetProperty("lookup").EnumerateArray())
            {
                string input = tc.GetProperty("input").GetString();
                var conv = BuildConverter(tc);
                var actual = conv.Lookup(input);

                string expectedOutput = tc.GetProperty("expected_output").GetString();
                bool expectedChanged = tc.GetProperty("expected_changed").GetBoolean();

                Assert.True(actual.Output == expectedOutput,
                    $"Lookup(\"{input}\").Output: expected \"{expectedOutput}\", got \"{actual.Output}\"");
                Assert.True(actual.Changed == expectedChanged,
                    $"Lookup(\"{input}\").Changed: expected {expectedChanged}, got {actual.Changed}");

                var expectedDetails = tc.GetProperty("expected_details").EnumerateArray().ToList();
                Assert.True(actual.Details.Count == expectedDetails.Count,
                    $"Lookup(\"{input}\"): expected {expectedDetails.Count} details, got {actual.Details.Count}");

                for (int i = 0; i < expectedDetails.Count; i++)
                {
                    var e = expectedDetails[i];
                    string eSource = e.GetProperty("source").GetString();
                    string eTarget = e.GetProperty("target").GetString();
                    string eLayer = e.GetProperty("layer").GetString();
                    int ePos = e.GetProperty("position").GetInt32();

                    Assert.True(actual.Details[i].Source == eSource,
                        $"Lookup(\"{input}\").Details[{i}].Source: expected \"{eSource}\", got \"{actual.Details[i].Source}\"");
                    Assert.True(actual.Details[i].Target == eTarget,
                        $"Lookup(\"{input}\").Details[{i}].Target: expected \"{eTarget}\", got \"{actual.Details[i].Target}\"");
                    Assert.True(actual.Details[i].Layer == eLayer,
                        $"Lookup(\"{input}\").Details[{i}].Layer: expected \"{eLayer}\", got \"{actual.Details[i].Layer}\"");
                    Assert.True(actual.Details[i].Position == ePos,
                        $"Lookup(\"{input}\").Details[{i}].Position: expected {ePos}, got {actual.Details[i].Position}");
                }
            }
        }

        [Fact]
        public void ExplainGolden()
        {
            foreach (var tc in _golden.RootElement.GetProperty("explain").EnumerateArray())
            {
                string input = tc.GetProperty("input").GetString();
                var converter = BuildConverter(tc);
                var actual = converter.Explain(input);
                Assert.Equal(tc.GetProperty("expected_output").GetString(), actual.Output);
                Assert.Equal(converter.Convert(input), actual.Output);
                using (var actualJson = JsonDocument.Parse(JsonSerializer.Serialize(actual.Events)))
                {
                    Assert.True(JsonEqual(
                        tc.GetProperty("expected_events"), actualJson.RootElement),
                        $"Explain(\"{input}\") events differ");
                }
            }
        }

        [Fact]
        public void JsonAdapterGolden()
        {
            Assert.Equal(ZhtwConvert.DataVersion,
                _jsonAdapter.RootElement.GetProperty("version").GetString());
            foreach (var tc in _jsonAdapter.RootElement.GetProperty("cases").EnumerateArray())
            {
                var converter = BuildConverter(tc);
                Assert.Equal(tc.GetProperty("expected").GetString(),
                    converter.ConvertJson(tc.GetProperty("input").GetString()));
            }
            foreach (var tc in _jsonAdapter.RootElement.GetProperty("reject").EnumerateArray())
            {
                var error = Assert.Throws<JsonAdapterException>(() =>
                    ZhtwConvert.ConvertJson(tc.GetProperty("input").GetString()));
                Assert.Equal(tc.GetProperty("error_code").GetString(), error.Code);
            }
        }

        private static bool JsonEqual(JsonElement left, JsonElement right)
        {
            if (left.ValueKind != right.ValueKind) return false;
            switch (left.ValueKind)
            {
                case JsonValueKind.Object:
                    var leftProperties = left.EnumerateObject().ToList();
                    var rightProperties = right.EnumerateObject().ToList();
                    if (leftProperties.Count != rightProperties.Count) return false;
                    for (int i = 0; i < leftProperties.Count; i++)
                    {
                        if (leftProperties[i].Name != rightProperties[i].Name ||
                            !JsonEqual(leftProperties[i].Value, rightProperties[i].Value)) return false;
                    }
                    return true;
                case JsonValueKind.Array:
                    var leftItems = left.EnumerateArray().ToList();
                    var rightItems = right.EnumerateArray().ToList();
                    if (leftItems.Count != rightItems.Count) return false;
                    for (int i = 0; i < leftItems.Count; i++)
                        if (!JsonEqual(leftItems[i], rightItems[i])) return false;
                    return true;
                case JsonValueKind.String:
                    return left.GetString() == right.GetString();
                case JsonValueKind.Number:
                    return left.GetRawText() == right.GetRawText();
                case JsonValueKind.True:
                case JsonValueKind.False:
                    return left.GetBoolean() == right.GetBoolean();
                case JsonValueKind.Null:
                    return true;
                default:
                    return false;
            }
        }
    }
}
