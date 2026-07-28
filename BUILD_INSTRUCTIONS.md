# MTR-MSD-Addon-Fabric — Build Instructions

## Requirements

- **Java 17 JDK** installed
- Internet access (Maven repositories need to be reachable)
- `JAVA_HOME` environment variable set to JDK 17

Verify:
```
java -version
echo %JAVA_HOME%
```

## Build

Open a terminal in the project directory and run:

```
gradlew build --no-daemon
```

The first build will take **5–10 minutes** as it downloads dependencies.

## Expected Output

Successful build ends with:
```
BUILD SUCCESSFUL in Xm Xs
```

The built JAR will be at:
```
fabric\build\libs\MTR-MSD-Addon-fabric-1.20.1-3.5.6-1.3.4-compat.jar
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `BUILD FAILED` + `Could not resolve` | Check your internet / proxy / VPN connection |
| Java version error | Make sure you're using JDK 17, not 21 |
| Gradle download timeout | Edit `gradle/wrapper/gradle-wrapper.properties` and use a Gradle mirror if needed |