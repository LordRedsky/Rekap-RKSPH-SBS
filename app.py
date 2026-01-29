import streamlit as st
import pandas as pd
from openpyxl import load_workbook
import numpy as np
import io


def process_excel_data_by_sheets(upload_file, base_file, summary_file):
    """
    Process the uploaded Excel file sheet by sheet and update the summary data according to the rules:
    - Match rows based on column B (index 1) values
    - For columns 4-11 (index 3-10): add new values to existing values
    - For column 12 (index 11): take the highest value between old and new
    """
    # Load the base data file to get the structure
    base_wb = load_workbook(base_file)
    base_ws = base_wb.active

    # Load the summary data file (or create from base if it doesn't exist)
    try:
        summary_wb = load_workbook(summary_file)
    except FileNotFoundError:
        # If summary file doesn't exist, copy from base file
        summary_wb = base_wb.copy()
        summary_wb.save(summary_file)

    # Get all sheet names in the uploaded file
    uploaded_excel = pd.ExcelFile(upload_file)
    sheet_names = uploaded_excel.sheet_names

    # Process each sheet one by one
    for sheet_name in sheet_names:
        # Load the current sheet
        uploaded_df = pd.read_excel(upload_file, sheet_name=sheet_name, header=None)

        # Get the active worksheet for the summary
        summary_ws = summary_wb.active

        # Create a mapping from column B values to row indices in the summary data
        summary_b_values = {}
        for row_idx in range(2, summary_ws.max_row + 1):  # Start from row 2 to skip header
            b_value = summary_ws.cell(row=row_idx, column=2).value  # Column B is index 2
            if b_value is not None and pd.notna(b_value):
                summary_b_values[b_value] = row_idx

        # Process each row in the current sheet
        for u_row_idx in range(1, len(uploaded_df)):  # Start from row 1 (second row)
            # Get the value in column B (index 1)
            b_value = uploaded_df.iloc[u_row_idx, 1]  # Column B is index 1

            # Skip if column B is empty
            if pd.isna(b_value):
                continue

            # Find matching row in summary data based on column B value
            if b_value not in summary_b_values:
                # If no matching row found, skip this entry
                continue

            summary_row_idx = summary_b_values[b_value]

            # Process columns D-K (indices 3-10): add new values to existing values
            for col_idx in range(3, 11):  # Columns D-K (indices 3-10)
                # Get current value in summary data
                summary_cell_value = summary_ws.cell(row=summary_row_idx, column=col_idx + 1).value

                # Get new value from uploaded data
                new_value = uploaded_df.iloc[u_row_idx, col_idx]  # Column index in uploaded data matches

                # Calculate new total if both values exist
                if pd.notna(summary_cell_value) and pd.notna(new_value):
                    result_value = summary_cell_value + new_value
                elif pd.notna(new_value):  # If summary value is empty, use new value
                    result_value = new_value
                elif pd.notna(summary_cell_value):  # If new value is empty, keep summary value
                    result_value = summary_cell_value
                else:  # Both are NaN
                    result_value = None

                # Update the cell with the calculated value
                summary_ws.cell(row=summary_row_idx, column=col_idx + 1, value=result_value)

            # For column L (index 11): take the highest value between old and new
            col_idx = 11  # Column L is index 11

            # Get current value in summary data
            summary_cell_value = summary_ws.cell(row=summary_row_idx, column=col_idx + 1).value

            # Get new value from uploaded data
            new_value = uploaded_df.iloc[u_row_idx, col_idx]  # Column L is index 11 in uploaded data

            # Calculate max value if both values exist
            if pd.notna(summary_cell_value) and pd.notna(new_value):
                result_value = max(summary_cell_value, new_value)
            elif pd.notna(new_value):  # If summary value is empty, use new value
                result_value = new_value
            elif pd.notna(summary_cell_value):  # If new value is empty, keep summary value
                result_value = summary_cell_value
            else:  # Both are NaN
                result_value = None

            # Update the cell with the calculated value
            summary_ws.cell(row=summary_row_idx, column=col_idx + 1, value=result_value)

        # Save the summary workbook after processing each sheet
        summary_wb.save(summary_file)

    # Return the final workbook for download
    return summary_wb


def main():
    st.title("Aplikasi Manajemen Data Perkebunan")

    st.write("""
    Aplikasi ini digunakan untuk mengelola data perkebunan dengan cara mengupload file Excel
    dan memproses datanya ke dalam file base data.
    """)

    # File uploader for the plantation data
    uploaded_file = st.file_uploader("Upload file data perkebunan (Excel)", type=["xlsx"])

    # Use the base data file and summary file from the project folder
    base_file_path = "Base data empty.xlsx"
    summary_file_path = "rekapan.xlsx"

    if uploaded_file:
        st.success("File data perkebunan berhasil diupload!")

        if st.button("Proses Data"):
            try:
                # Process the data sheet by sheet and update the summary file
                updated_workbook = process_excel_data_by_sheets(uploaded_file, base_file_path, summary_file_path)

                # Prepare the result for download
                output = io.BytesIO()
                updated_workbook.save(output)
                output.seek(0)

                st.download_button(
                    label="Unduh File Hasil",
                    data=output,
                    file_name="hasil_proses_perkebunan.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

                st.success("Data berhasil diproses! File rekapan.xlsx juga telah diperbarui. Silakan unduh hasilnya.")

            except FileNotFoundError as e:
                st.error(f"File tidak ditemukan: {str(e)}. Pastikan file-file tersebut ada di folder aplikasi.")
            except Exception as e:
                st.error(f"Terjadi kesalahan saat memproses data: {str(e)}")
    else:
        st.info("Silakan upload file data perkebunan (Excel)")


if __name__ == "__main__":
    main()