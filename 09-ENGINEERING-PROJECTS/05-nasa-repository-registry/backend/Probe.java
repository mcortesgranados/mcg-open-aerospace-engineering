import java.sql.*;

/**
 * Connectivity probe for the Access registry.
 *
 * Isolates the one step that cannot be guessed: whether UCanAccess can open the
 * .accdb and expose the lower-case table/column names the API expects. Run it
 * before starting the Spring service:
 *
 *   mvn -q dependency:build-classpath -Dmdep.outputFile=cp.txt
 *   javac -cp (Get-Content cp.txt) Probe.java
 *   java -cp ".;$(Get-Content cp.txt)" Probe ../../db/nasa_github_repositories.accdb
 */
public class Probe {

    public static void main(String[] args) throws Exception {
        String path = args.length > 0 ? args[0] : "../../db/nasa_github_repositories.accdb";
        String url = "jdbc:ucanaccess://" + path + ";readonly=true";
        System.out.println("url: " + url);

        try (Connection cn = DriverManager.getConnection(url)) {
            System.out.println("connected: " + cn.getMetaData().getDatabaseProductVersion());

            try (Statement st = cn.createStatement();
                 ResultSet rs = st.executeQuery("SELECT COUNT(*) AS c FROM nasa_github_repositories")) {
                rs.next();
                System.out.println("rows: " + rs.getInt("c"));
            }

            String sql = "SELECT repo_name, language, license, age_value, age_unit, is_public "
                       + "FROM nasa_github_repositories ORDER BY last_pushed DESC";
            try (Statement st = cn.createStatement();
                 ResultSet rs = st.executeQuery(sql)) {
                ResultSetMetaData md = rs.getMetaData();
                StringBuilder head = new StringBuilder("columns: ");
                for (int i = 1; i <= md.getColumnCount(); i++) {
                    head.append(md.getColumnLabel(i)).append("(").append(md.getColumnTypeName(i)).append(") ");
                }
                System.out.println(head);
                int n = 0;
                while (rs.next() && n++ < 3) {
                    System.out.printf("  %-20s %-18s %-28s %d %-7s %s%n",
                            rs.getString("repo_name"), rs.getString("language"), rs.getString("license"),
                            rs.getInt("age_value"), rs.getString("age_unit"), rs.getBoolean("is_public"));
                }
            }
            System.out.println("PROBE OK");
        }
    }
}
