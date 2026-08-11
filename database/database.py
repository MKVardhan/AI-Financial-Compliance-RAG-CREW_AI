import psycopg2

from config.settings import DATABASE_URL


def get_connection():
    return psycopg2.connect(DATABASE_URL)


def get_case_statistics():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT
                COUNT(*),
                AVG(resolution_hours),
                AVG(risk_score)
            FROM financial_cases
            """
        )

        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


def get_high_risk_cases():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT
                case_id,
                customer_type,
                case_type,
                compliance_area,
                severity,
                status,
                resolution_hours,
                risk_score,
                description
            FROM financial_cases
            WHERE risk_score >= 80
            ORDER BY risk_score DESC
            """
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_compliance_area_breakdown():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT
                compliance_area,
                COUNT(*)
            FROM financial_cases
            GROUP BY compliance_area
            ORDER BY COUNT(*) DESC
            """
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_resolution_by_case_type():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT
                case_type,
                AVG(resolution_hours)
            FROM financial_cases
            GROUP BY case_type
            ORDER BY AVG(resolution_hours) DESC
            """
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_critical_cases():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT
                case_id,
                customer_type,
                case_type,
                compliance_area,
                severity,
                status,
                resolution_hours,
                risk_score,
                description
            FROM financial_cases
            WHERE severity = 'Critical'
            ORDER BY risk_score DESC
            """
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_compliance_metrics():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT
                compliance_area,
                compliance_rate,
                open_issues,
                audit_findings,
                reporting_period
            FROM compliance_metrics
            ORDER BY reporting_period, compliance_area
            """
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_latest_compliance_metrics():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT
                compliance_area,
                compliance_rate,
                open_issues,
                audit_findings,
                reporting_period
            FROM compliance_metrics
            WHERE reporting_period = (
                SELECT MAX(reporting_period)
                FROM compliance_metrics
            )
            ORDER BY compliance_rate ASC
            """
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()