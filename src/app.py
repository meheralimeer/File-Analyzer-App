import streamlit as st
from collections import Counter

class FileAnalyzer:
    """A class to analyze text files."""

    def __init__(self, file_content):
        self.content = file_content

    def count_lines(self):
        """Counts the number of lines in the file."""
        return len(self.content.splitlines())

    def count_words(self):
        """Counts the number of words in the file."""
        return len(self.content.split())

    def count_characters(self):
        """Counts the number of characters in the file."""
        return len(self.content)

    def get_most_frequent_words(self, n=10):
        """Finds the most frequent words in the file."""
        # A simple way to clean words: lowercase and remove basic punctuation
        words = self.content.lower().split()
        cleaned_words = [word.strip('.,!?"\'') for word in words]
        return Counter(cleaned_words).most_common(n)

def main():
    st.title("File Analyzer App")
    st.write("Upload a text file to see its analysis.")

    uploaded_file = st.file_uploader("Choose a file", type=['txt', 'md', 'log', 'py', 'js'])

    if uploaded_file is not None:
        # To read file as string:
        try:
            string_data = uploaded_file.getvalue().decode("utf-8")
            st.subheader("File Content")
            st.text_area("Content", string_data, height=250)

            analyzer = FileAnalyzer(string_data)

            st.subheader("Analysis")
            col1, col2, col3 = st.columns(3)
            col1.metric("Lines", analyzer.count_lines())
            col2.metric("Words", analyzer.count_words())
            col3.metric("Characters", analyzer.count_characters())

            st.subheader(f"Top 10 Most Frequent Words")
            most_common = analyzer.get_most_frequent_words()
            for word, count in most_common:
                st.write(f"- **{word}**: {count}")

        except Exception as e:
            st.error(f"Error processing file: {e}")


if __name__ == "__main__":
    main()
