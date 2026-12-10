from langchain_core.output_parsers import (
    StrOutputParser,
    JsonOutputParser,
    CommaSeparatedListOutputParser
)

# 1. String Output Parser
string_parser = StrOutputParser()

# 2. JSON Output Parser
json_parser = JsonOutputParser()

# 3. Comma Separated List Parser
list_parser = CommaSeparatedListOutputParser()