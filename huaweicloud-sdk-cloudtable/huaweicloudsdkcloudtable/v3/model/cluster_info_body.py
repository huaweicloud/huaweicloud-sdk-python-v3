# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ClusterInfoBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'feature_map': 'dict(str, str)',
        'cluster_instance_info': 'list[CreateClusterInstanceBody]'
    }

    attribute_map = {
        'feature_map': 'feature_map',
        'cluster_instance_info': 'cluster_instance_info'
    }

    def __init__(self, feature_map=None, cluster_instance_info=None):
        r"""ClusterInfoBody

        The model defined in huaweicloud sdk

        :param feature_map: **参数解释**：集群特性开关集合，键为特性名，值为字符串。不同引擎允许的键不同，传入当前引擎不支持的键时请求会被拒绝。 **约束限制**：必选，不能为空对象。按键的必选性与支持的引擎见下表：必选表示创建时必须传；条件必选表示满足条件时必须传；可选表示不传时保持默认或关闭。 enable 开头的键只接受字符串 true 或 false。 **取值范围**：键值对个数 1-100，每个值长度 1-255。只被单个引擎支持的键归入引擎专属配置，被多个引擎共用的键归入通用配置，两者互不重叠。 **默认取值**：不涉及。  通用配置（多个引擎共用）：  | 键 | 必选性 | 支持的引擎 | 作用与取值 | | --- | --- | --- | --- | | flavor_disk_type | 必选 | hbase、doris、starrocks、clickhouse | 磁盘形态。固定取值 evs_type（云存储）；缺失或取其他值时请求会被拒绝 | | enable_broker | 可选 | doris、starrocks | 开启 Broker，用于访问 OBS 冷数据。取值 true、false | | enable_http_auth | 可选 | doris、starrocks | 开启 HTTP 认证。取值 true、false；doris 指 8040 端口 HTTP 认证，版本需在支持清单内，否则实际按 false 生效；starrocks 为通用 HTTP 认证开关 |  引擎专属配置（仅该引擎支持）：  | 引擎 | 键 | 必选性 | 作用与取值 | | --- | --- | --- | --- | | hbase | storage_io_type | 条件必选 | 磁盘 IO 类型。取值 COMMON、HIGH、NORMALHIGH、ULTRAHIGH、EXTREMEHIGH；hbase 引擎创建时必填，缺失时请求会被拒绝；取 COMMON（普通 IO）时 storage_size 由服务端置为上限值 | | hbase | storage_size | 可选 | 单节点存储容量。取值 800-10240，单位 GB；仅磁盘 IO 类型不为 COMMON 时有效，越界时取最小值；COMMON 场景下该字段不生效 | | hbase | thrift_enable | 可选 | 开启 Thrift Server。取值 true、false；安全模式下不允许开启 | | hbase | ssl_enable | 可选 | 开启安全通道，RPC 保护级别由 authentication 提升为 privacy。取值 true、false | | doris | compute_storage_mode | 可选 | 存算模式。取值 local（存算一体）、cloud（存算分离）；须与 datastore.version 匹配，不传时默认为 local；当 datastore.version 为存算分离版本时必须显式传 cloud，缺省按 local 处理会因版本与模式不匹配返回 CloudTable.4223 | | doris | enable_https | 可选 | 开启 HTTPS 访问并下发证书配置。取值 true、false | | clickhouse | ck_deploy_mode | 必选 | 部署模式。dual（双副本高可用）、singleReplica（单副本高可用）；缺失时请求会被拒绝| | clickhouse | ck_keeper_type | 必选 | 元数据组件类型，固定取 zookeeper；缺失时请求会被拒绝 | | clickhouse | ck_enable_ssl | 必选 | 是否开启通道加密。取值 true、false；缺失或非布尔值时请求会被拒绝 |
        :type feature_map: dict(str, str)
        :param cluster_instance_info: **参数解释**：集群各角色节点的配置列表。 **约束限制**：必选，至少 1 个元素；同一引擎下各角色的规格与磁盘需分别给出，节点总数不能超过 300。 **取值范围**：数组元素个数 1-300。 **默认取值**：不涉及。
        :type cluster_instance_info: list[:class:`huaweicloudsdkcloudtable.v3.CreateClusterInstanceBody`]
        """
        
        

        self._feature_map = None
        self._cluster_instance_info = None
        self.discriminator = None

        self.feature_map = feature_map
        self.cluster_instance_info = cluster_instance_info

    @property
    def feature_map(self):
        r"""Gets the feature_map of this ClusterInfoBody.

        **参数解释**：集群特性开关集合，键为特性名，值为字符串。不同引擎允许的键不同，传入当前引擎不支持的键时请求会被拒绝。 **约束限制**：必选，不能为空对象。按键的必选性与支持的引擎见下表：必选表示创建时必须传；条件必选表示满足条件时必须传；可选表示不传时保持默认或关闭。 enable 开头的键只接受字符串 true 或 false。 **取值范围**：键值对个数 1-100，每个值长度 1-255。只被单个引擎支持的键归入引擎专属配置，被多个引擎共用的键归入通用配置，两者互不重叠。 **默认取值**：不涉及。  通用配置（多个引擎共用）：  | 键 | 必选性 | 支持的引擎 | 作用与取值 | | --- | --- | --- | --- | | flavor_disk_type | 必选 | hbase、doris、starrocks、clickhouse | 磁盘形态。固定取值 evs_type（云存储）；缺失或取其他值时请求会被拒绝 | | enable_broker | 可选 | doris、starrocks | 开启 Broker，用于访问 OBS 冷数据。取值 true、false | | enable_http_auth | 可选 | doris、starrocks | 开启 HTTP 认证。取值 true、false；doris 指 8040 端口 HTTP 认证，版本需在支持清单内，否则实际按 false 生效；starrocks 为通用 HTTP 认证开关 |  引擎专属配置（仅该引擎支持）：  | 引擎 | 键 | 必选性 | 作用与取值 | | --- | --- | --- | --- | | hbase | storage_io_type | 条件必选 | 磁盘 IO 类型。取值 COMMON、HIGH、NORMALHIGH、ULTRAHIGH、EXTREMEHIGH；hbase 引擎创建时必填，缺失时请求会被拒绝；取 COMMON（普通 IO）时 storage_size 由服务端置为上限值 | | hbase | storage_size | 可选 | 单节点存储容量。取值 800-10240，单位 GB；仅磁盘 IO 类型不为 COMMON 时有效，越界时取最小值；COMMON 场景下该字段不生效 | | hbase | thrift_enable | 可选 | 开启 Thrift Server。取值 true、false；安全模式下不允许开启 | | hbase | ssl_enable | 可选 | 开启安全通道，RPC 保护级别由 authentication 提升为 privacy。取值 true、false | | doris | compute_storage_mode | 可选 | 存算模式。取值 local（存算一体）、cloud（存算分离）；须与 datastore.version 匹配，不传时默认为 local；当 datastore.version 为存算分离版本时必须显式传 cloud，缺省按 local 处理会因版本与模式不匹配返回 CloudTable.4223 | | doris | enable_https | 可选 | 开启 HTTPS 访问并下发证书配置。取值 true、false | | clickhouse | ck_deploy_mode | 必选 | 部署模式。dual（双副本高可用）、singleReplica（单副本高可用）；缺失时请求会被拒绝| | clickhouse | ck_keeper_type | 必选 | 元数据组件类型，固定取 zookeeper；缺失时请求会被拒绝 | | clickhouse | ck_enable_ssl | 必选 | 是否开启通道加密。取值 true、false；缺失或非布尔值时请求会被拒绝 |

        :return: The feature_map of this ClusterInfoBody.
        :rtype: dict(str, str)
        """
        return self._feature_map

    @feature_map.setter
    def feature_map(self, feature_map):
        r"""Sets the feature_map of this ClusterInfoBody.

        **参数解释**：集群特性开关集合，键为特性名，值为字符串。不同引擎允许的键不同，传入当前引擎不支持的键时请求会被拒绝。 **约束限制**：必选，不能为空对象。按键的必选性与支持的引擎见下表：必选表示创建时必须传；条件必选表示满足条件时必须传；可选表示不传时保持默认或关闭。 enable 开头的键只接受字符串 true 或 false。 **取值范围**：键值对个数 1-100，每个值长度 1-255。只被单个引擎支持的键归入引擎专属配置，被多个引擎共用的键归入通用配置，两者互不重叠。 **默认取值**：不涉及。  通用配置（多个引擎共用）：  | 键 | 必选性 | 支持的引擎 | 作用与取值 | | --- | --- | --- | --- | | flavor_disk_type | 必选 | hbase、doris、starrocks、clickhouse | 磁盘形态。固定取值 evs_type（云存储）；缺失或取其他值时请求会被拒绝 | | enable_broker | 可选 | doris、starrocks | 开启 Broker，用于访问 OBS 冷数据。取值 true、false | | enable_http_auth | 可选 | doris、starrocks | 开启 HTTP 认证。取值 true、false；doris 指 8040 端口 HTTP 认证，版本需在支持清单内，否则实际按 false 生效；starrocks 为通用 HTTP 认证开关 |  引擎专属配置（仅该引擎支持）：  | 引擎 | 键 | 必选性 | 作用与取值 | | --- | --- | --- | --- | | hbase | storage_io_type | 条件必选 | 磁盘 IO 类型。取值 COMMON、HIGH、NORMALHIGH、ULTRAHIGH、EXTREMEHIGH；hbase 引擎创建时必填，缺失时请求会被拒绝；取 COMMON（普通 IO）时 storage_size 由服务端置为上限值 | | hbase | storage_size | 可选 | 单节点存储容量。取值 800-10240，单位 GB；仅磁盘 IO 类型不为 COMMON 时有效，越界时取最小值；COMMON 场景下该字段不生效 | | hbase | thrift_enable | 可选 | 开启 Thrift Server。取值 true、false；安全模式下不允许开启 | | hbase | ssl_enable | 可选 | 开启安全通道，RPC 保护级别由 authentication 提升为 privacy。取值 true、false | | doris | compute_storage_mode | 可选 | 存算模式。取值 local（存算一体）、cloud（存算分离）；须与 datastore.version 匹配，不传时默认为 local；当 datastore.version 为存算分离版本时必须显式传 cloud，缺省按 local 处理会因版本与模式不匹配返回 CloudTable.4223 | | doris | enable_https | 可选 | 开启 HTTPS 访问并下发证书配置。取值 true、false | | clickhouse | ck_deploy_mode | 必选 | 部署模式。dual（双副本高可用）、singleReplica（单副本高可用）；缺失时请求会被拒绝| | clickhouse | ck_keeper_type | 必选 | 元数据组件类型，固定取 zookeeper；缺失时请求会被拒绝 | | clickhouse | ck_enable_ssl | 必选 | 是否开启通道加密。取值 true、false；缺失或非布尔值时请求会被拒绝 |

        :param feature_map: The feature_map of this ClusterInfoBody.
        :type feature_map: dict(str, str)
        """
        self._feature_map = feature_map

    @property
    def cluster_instance_info(self):
        r"""Gets the cluster_instance_info of this ClusterInfoBody.

        **参数解释**：集群各角色节点的配置列表。 **约束限制**：必选，至少 1 个元素；同一引擎下各角色的规格与磁盘需分别给出，节点总数不能超过 300。 **取值范围**：数组元素个数 1-300。 **默认取值**：不涉及。

        :return: The cluster_instance_info of this ClusterInfoBody.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.CreateClusterInstanceBody`]
        """
        return self._cluster_instance_info

    @cluster_instance_info.setter
    def cluster_instance_info(self, cluster_instance_info):
        r"""Sets the cluster_instance_info of this ClusterInfoBody.

        **参数解释**：集群各角色节点的配置列表。 **约束限制**：必选，至少 1 个元素；同一引擎下各角色的规格与磁盘需分别给出，节点总数不能超过 300。 **取值范围**：数组元素个数 1-300。 **默认取值**：不涉及。

        :param cluster_instance_info: The cluster_instance_info of this ClusterInfoBody.
        :type cluster_instance_info: list[:class:`huaweicloudsdkcloudtable.v3.CreateClusterInstanceBody`]
        """
        self._cluster_instance_info = cluster_instance_info

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, ClusterInfoBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
