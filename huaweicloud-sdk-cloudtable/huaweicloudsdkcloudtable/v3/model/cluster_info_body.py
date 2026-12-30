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

        :param feature_map: **参数解释**：集群特性开关集合，键为特性名，值为字符串。不同引擎允许的键不同，传入当前引擎不支持的键时请求会被拒绝。 **约束限制**： - 按键的必选性与支持的引擎见下表。 - 必选：创建时必须传 - 条件必选：满足条件时必须传 - 可选：不传时保持默认或关闭 - enable开头的键只接受字符串true或false - 只被单个引擎支持的键归入引擎专属配置，被多个引擎共用的键归入通用配置，两者互不重叠  **取值范围**：键值对个数1-100，每个值长度为1-255个字符。 **默认取值**：不涉及  | 键 | 必选性 | 支持的引擎 | 作用与取值 | |---|---|---|---| | flavor_disk_type | 必选 | hbase、doris、starrocks、clickhouse | 磁盘形态。固定取值evs_type（云存储）。缺失或取其他值时请求会被拒绝 | | enable_broker | 可选 | doris、starrocks | 是否开启Broker，用于访问OBS冷数据。true：开启Brokerfalse：关闭Broker |  | 引擎 | 键 | 必选性 | 作用与取值 | |---|---|---|---| | hbase | thrift_enable | 可选 | 是否开启Thrift Server。true：开启Thrift Serverfalse：不开启Thrift Server安全模式下不允许开启Thrift Server。 | | hbase | ssl_enable | 可选 | 是否开启安全通道。true：开启安全通道false：不开启安全通道 | | doris | compute_storage_mode | 可选 | 存储模式。local：存算一体模式cloud：存算分离模式 | | doris | enable_https | 可选 | 是否开启HTTPS认证。true：开启HTTPS认证false：关闭HTTPS认证 | | doris | enable_http_auth | 可选 | 是否开启接口认证。true：开启接口认证false：不开启接口认证 | | clickhouse | ck_deploy_mode | 必选 | 部署模式。缺失时请求会被拒绝。取single时，cluster_instance_info只能包含一项server且instance_num必须为1。single：单副本dual：双副本高可用singleReplica：单副本高可用 | | clickhouse | ck_keeper_type | 必选 | 元数据组件类型，固定取zookeeper，缺失时请求会被拒绝。 | | clickhouse | ck_enable_ssl | 必选 | 是否开启通道加密。缺失或非布尔值时请求会被拒绝。true：开启通道加密false：关闭通道加密 |
        :type feature_map: dict(str, str)
        :param cluster_instance_info: **参数解释**：集群各角色节点的配置列表。 **约束限制**：至少1个元素，同一引擎下各角色的规格与磁盘需分别给出，节点总数不能超过300。 **取值范围**：数组元素个数1-300。 **默认取值**：不涉及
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

        **参数解释**：集群特性开关集合，键为特性名，值为字符串。不同引擎允许的键不同，传入当前引擎不支持的键时请求会被拒绝。 **约束限制**： - 按键的必选性与支持的引擎见下表。 - 必选：创建时必须传 - 条件必选：满足条件时必须传 - 可选：不传时保持默认或关闭 - enable开头的键只接受字符串true或false - 只被单个引擎支持的键归入引擎专属配置，被多个引擎共用的键归入通用配置，两者互不重叠  **取值范围**：键值对个数1-100，每个值长度为1-255个字符。 **默认取值**：不涉及  | 键 | 必选性 | 支持的引擎 | 作用与取值 | |---|---|---|---| | flavor_disk_type | 必选 | hbase、doris、starrocks、clickhouse | 磁盘形态。固定取值evs_type（云存储）。缺失或取其他值时请求会被拒绝 | | enable_broker | 可选 | doris、starrocks | 是否开启Broker，用于访问OBS冷数据。true：开启Brokerfalse：关闭Broker |  | 引擎 | 键 | 必选性 | 作用与取值 | |---|---|---|---| | hbase | thrift_enable | 可选 | 是否开启Thrift Server。true：开启Thrift Serverfalse：不开启Thrift Server安全模式下不允许开启Thrift Server。 | | hbase | ssl_enable | 可选 | 是否开启安全通道。true：开启安全通道false：不开启安全通道 | | doris | compute_storage_mode | 可选 | 存储模式。local：存算一体模式cloud：存算分离模式 | | doris | enable_https | 可选 | 是否开启HTTPS认证。true：开启HTTPS认证false：关闭HTTPS认证 | | doris | enable_http_auth | 可选 | 是否开启接口认证。true：开启接口认证false：不开启接口认证 | | clickhouse | ck_deploy_mode | 必选 | 部署模式。缺失时请求会被拒绝。取single时，cluster_instance_info只能包含一项server且instance_num必须为1。single：单副本dual：双副本高可用singleReplica：单副本高可用 | | clickhouse | ck_keeper_type | 必选 | 元数据组件类型，固定取zookeeper，缺失时请求会被拒绝。 | | clickhouse | ck_enable_ssl | 必选 | 是否开启通道加密。缺失或非布尔值时请求会被拒绝。true：开启通道加密false：关闭通道加密 |

        :return: The feature_map of this ClusterInfoBody.
        :rtype: dict(str, str)
        """
        return self._feature_map

    @feature_map.setter
    def feature_map(self, feature_map):
        r"""Sets the feature_map of this ClusterInfoBody.

        **参数解释**：集群特性开关集合，键为特性名，值为字符串。不同引擎允许的键不同，传入当前引擎不支持的键时请求会被拒绝。 **约束限制**： - 按键的必选性与支持的引擎见下表。 - 必选：创建时必须传 - 条件必选：满足条件时必须传 - 可选：不传时保持默认或关闭 - enable开头的键只接受字符串true或false - 只被单个引擎支持的键归入引擎专属配置，被多个引擎共用的键归入通用配置，两者互不重叠  **取值范围**：键值对个数1-100，每个值长度为1-255个字符。 **默认取值**：不涉及  | 键 | 必选性 | 支持的引擎 | 作用与取值 | |---|---|---|---| | flavor_disk_type | 必选 | hbase、doris、starrocks、clickhouse | 磁盘形态。固定取值evs_type（云存储）。缺失或取其他值时请求会被拒绝 | | enable_broker | 可选 | doris、starrocks | 是否开启Broker，用于访问OBS冷数据。true：开启Brokerfalse：关闭Broker |  | 引擎 | 键 | 必选性 | 作用与取值 | |---|---|---|---| | hbase | thrift_enable | 可选 | 是否开启Thrift Server。true：开启Thrift Serverfalse：不开启Thrift Server安全模式下不允许开启Thrift Server。 | | hbase | ssl_enable | 可选 | 是否开启安全通道。true：开启安全通道false：不开启安全通道 | | doris | compute_storage_mode | 可选 | 存储模式。local：存算一体模式cloud：存算分离模式 | | doris | enable_https | 可选 | 是否开启HTTPS认证。true：开启HTTPS认证false：关闭HTTPS认证 | | doris | enable_http_auth | 可选 | 是否开启接口认证。true：开启接口认证false：不开启接口认证 | | clickhouse | ck_deploy_mode | 必选 | 部署模式。缺失时请求会被拒绝。取single时，cluster_instance_info只能包含一项server且instance_num必须为1。single：单副本dual：双副本高可用singleReplica：单副本高可用 | | clickhouse | ck_keeper_type | 必选 | 元数据组件类型，固定取zookeeper，缺失时请求会被拒绝。 | | clickhouse | ck_enable_ssl | 必选 | 是否开启通道加密。缺失或非布尔值时请求会被拒绝。true：开启通道加密false：关闭通道加密 |

        :param feature_map: The feature_map of this ClusterInfoBody.
        :type feature_map: dict(str, str)
        """
        self._feature_map = feature_map

    @property
    def cluster_instance_info(self):
        r"""Gets the cluster_instance_info of this ClusterInfoBody.

        **参数解释**：集群各角色节点的配置列表。 **约束限制**：至少1个元素，同一引擎下各角色的规格与磁盘需分别给出，节点总数不能超过300。 **取值范围**：数组元素个数1-300。 **默认取值**：不涉及

        :return: The cluster_instance_info of this ClusterInfoBody.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.CreateClusterInstanceBody`]
        """
        return self._cluster_instance_info

    @cluster_instance_info.setter
    def cluster_instance_info(self, cluster_instance_info):
        r"""Sets the cluster_instance_info of this ClusterInfoBody.

        **参数解释**：集群各角色节点的配置列表。 **约束限制**：至少1个元素，同一引擎下各角色的规格与磁盘需分别给出，节点总数不能超过300。 **取值范围**：数组元素个数1-300。 **默认取值**：不涉及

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
