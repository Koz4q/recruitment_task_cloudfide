import pandas as pd
import re

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    """
    Adds a virtual column to a pandas DataFrame based on a mathematical expression.
    """
    # Validate the new column name
    if not re.fullmatch(r'[a-zA-Z_]+', new_column):
        return pd.DataFrame([])

    # Validate existing DataFrame column names
    for col in df.columns:
        if not re.fullmatch(r'[a-zA-Z_]+', str(col)):
            return pd.DataFrame([])

    # Validate the 'role' expression
    if not re.fullmatch(r'[a-zA-Z_0-9\s\+\-\*]+', role):
        return pd.DataFrame([])

    try:
        # We create a copy to ensure we don't modify the original 'df'
        result_df = df.copy()
        
        # eval() handles the math and column lookups automatically
        result_df[new_column] = result_df.eval(role)
        
        return result_df
        
    except Exception:
        # If a column in 'role' doesn't exist or math fails, return empty DF
        return pd.DataFrame([])

# --- TEST SUITE  ---

def test_sum_of_two_columns():
    df = pd.DataFrame([[1, 1]] * 2, columns=["label_one", "label_two"])
    df_expected = pd.DataFrame([[1, 1, 2]] * 2, columns=["label_one", "label_two", "label_three"])
    df_result = add_virtual_column(df, "label_one+label_two", "label_three")
    assert df_result.equals(df_expected), f"Sum failed.\nResult:\n{df_result}"

def test_multiplication_of_two_columns():
    df = pd.DataFrame([[1, 1]] * 2, columns=["label_one", "label_two"])
    df_expected = pd.DataFrame([[1, 1, 1]] * 2, columns=["label_one", "label_two", "label_three"])
    df_result = add_virtual_column(df, "label_one * label_two", "label_three")
    assert df_result.equals(df_expected), f"Multiplication failed.\nResult:\n{df_result}"

def test_subtraction_of_two_columns():
    df = pd.DataFrame([[1, 1]] * 2, columns=["label_one", "label_two"])
    df_expected = pd.DataFrame([[1, 1, 0]] * 2, columns=["label_one", "label_two", "label_three"])
    df_result = add_virtual_column(df, "label_one - label_two", "label_three")
    assert df_result.equals(df_expected), f"Subtraction failed.\nResult:\n{df_result}"

def test_empty_result_when_invalid_labels():
    # New column has a number
    df = pd.DataFrame([[1, 2]] * 3, columns=["label_one", "label_two"])
    df_result = add_virtual_column(df, "label_one + label_two", "label3")
    assert df_result.empty

    # Existing column has a hyphen
    df2 = pd.DataFrame([[1, 2]] * 3, columns=["label-one", "label_two"])
    df_result2 = add_virtual_column(df2, "label-one + label_two", "label")
    assert df_result2.empty

def test_empty_result_when_invalid_rules():
    df = pd.DataFrame([[1, 1]] * 2, columns=["label_one", "label_two"])
    # Invalid character '\' (using raw string to fix warning)
    df_result = add_virtual_column(df, r"label_one \ label_two", "label_three")
    assert df_result.empty

    # Invalid character '&'
    df_result2 = add_virtual_column(df, "label&one + label_two", "label_three")
    assert df_result2.empty

    # Column name doesn't exist in DF
    df_result3 = add_virtual_column(df, "label_five + label_two", "label_three")
    assert df_result3.empty

def test_when_extra_spaces_in_rules():
    df = pd.DataFrame([[1, 1]] * 2, columns=["label_one", "label_two"])
    df_expected = pd.DataFrame([[1, 1, 2]] * 2, columns=["label_one", "label_two", "label_three"])
    
    # No spaces
    assert add_virtual_column(df, "label_one+label_two", "label_three").equals(df_expected)
    # Spaces between operations
    assert add_virtual_column(df, "label_one + label_two ", "label_three").equals(df_expected)
    # Spaces at start/end
    assert add_virtual_column(df, " label_one + label_two ", "label_three").equals(df_expected)

# --- MAIN EXECUTION ---

if __name__ == "__main__":
    test_functions = [
        test_sum_of_two_columns,
        test_multiplication_of_two_columns,
        test_subtraction_of_two_columns,
        test_empty_result_when_invalid_labels,
        test_empty_result_when_invalid_rules,
        test_when_extra_spaces_in_rules
    ]
    
    print("Cloudfide Recruitment Task - Test Runner")
    print("=" * 40)
    
    for test in test_functions:
        try:
            test()
            print(f" {test.__name__}: PASSED")
        except AssertionError as e:
            print(f" {test.__name__}: FAILED\n{e}")
        except Exception as e:
            print(f" {test.__name__}: ERROR ({type(e).__name__}: {e})")

    print("=" * 40)
    print("Verification complete.")