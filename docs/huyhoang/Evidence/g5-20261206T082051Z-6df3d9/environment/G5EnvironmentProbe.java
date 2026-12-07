import org.testcontainers.containers.MySQLContainer;
import org.testcontainers.DockerClientFactory;
import java.sql.*;
import java.util.*;
import java.nio.file.*;
import com.fasterxml.jackson.databind.ObjectMapper;
public class G5EnvironmentProbe {
 public static void main(String[] args) throws Exception {
  Map<String,Object> observed=new LinkedHashMap<>();
  try(MySQLContainer<?> mysql=new MySQLContainer<>("mysql:8.4").withDatabaseName("g5_environment_preflight")) {
   mysql.start();
   observed.put("container_id",mysql.getContainerId());
   observed.put("image_id",mysql.getContainerInfo().getImageId());
   observed.put("image_digests",DockerClientFactory.instance().client().inspectImageCmd("mysql:8.4").exec().getRepoDigests());
   observed.put("mapped_mysql_port",mysql.getMappedPort(3306));
   try(Connection c=DriverManager.getConnection(mysql.getJdbcUrl(),mysql.getUsername(),mysql.getPassword()); Statement st=c.createStatement(); ResultSet rs=st.executeQuery("SELECT VERSION() AS mysql_version,@@transaction_isolation AS isolation_level,@@default_storage_engine AS engine,@@session.time_zone AS timezone")) {
    rs.next(); for(int i=1;i<=rs.getMetaData().getColumnCount();i++)observed.put(rs.getMetaData().getColumnLabel(i),rs.getString(i));
    observed.put("jdbc_driver",c.getMetaData().getDriverVersion());
   }
  }
  observed.put("probe_container_closed",true);
  new ObjectMapper().writerWithDefaultPrettyPrinter().writeValue(Path.of(args[0]).toFile(),observed);
  System.out.println("PREFLIGHT_MYSQL_TESTCONTAINERS_PASS");
 }
}
