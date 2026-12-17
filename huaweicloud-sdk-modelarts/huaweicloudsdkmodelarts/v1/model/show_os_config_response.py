# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowOsConfigResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'network_cidrs': 'list[str]',
        'network_quota': 'int',
        'network_subnet_types': 'list[str]',
        'pool_quota': 'int',
        'pool_high_available': 'bool',
        'max_pool_flavors': 'int',
        'cluster_flavor_specs': 'str',
        'license_scope_type': 'str',
        'node_os_version_support': 'list[OsVersion]',
        'volume_types': 'list[str]',
        'pool_scope_plugins': 'list[PoolScopePlugin]',
        'lite_cluster_support_cce_versions': 'list[str]',
        'auto_recovery_defaults': 'IdleAutoRecoveryDefaults'
    }

    attribute_map = {
        'network_cidrs': 'networkCidrs',
        'network_quota': 'networkQuota',
        'network_subnet_types': 'networkSubnetTypes',
        'pool_quota': 'poolQuota',
        'pool_high_available': 'poolHighAvailable',
        'max_pool_flavors': 'maxPoolFlavors',
        'cluster_flavor_specs': 'clusterFlavorSpecs',
        'license_scope_type': 'licenseScopeType',
        'node_os_version_support': 'nodeOSVersionSupport',
        'volume_types': 'volumeTypes',
        'pool_scope_plugins': 'poolScopePlugins',
        'lite_cluster_support_cce_versions': 'liteClusterSupportCceVersions',
        'auto_recovery_defaults': 'autoRecoveryDefaults'
    }

    def __init__(self, network_cidrs=None, network_quota=None, network_subnet_types=None, pool_quota=None, pool_high_available=None, max_pool_flavors=None, cluster_flavor_specs=None, license_scope_type=None, node_os_version_support=None, volume_types=None, pool_scope_plugins=None, lite_cluster_support_cce_versions=None, auto_recovery_defaults=None):
        r"""ShowOsConfigResponse

        The model defined in huaweicloud sdk

        :param network_cidrs: **参数解释**：网络配置项。
        :type network_cidrs: list[str]
        :param network_quota: **参数解释**：用户可创建网络个数配额。 **取值范围**：不涉及
        :type network_quota: int
        :param network_subnet_types: **参数解释**：可选的网络子网类型列表。
        :type network_subnet_types: list[str]
        :param pool_quota: **参数解释**：用户可创建资源池个数配额。 **取值范围**：不涉及
        :type pool_quota: int
        :param pool_high_available: **参数解释**：当前环境/局点是否支持创建高可用资源池。 **取值范围**： - true：支持 - false：不支持
        :type pool_high_available: bool
        :param max_pool_flavors: **参数解释**：资源池支持包含的最多的资源规格数量。 **取值范围**：不涉及。
        :type max_pool_flavors: int
        :param cluster_flavor_specs: **参数解释**：k8s集群管理节点规格列表。 **取值范围**：不涉及。
        :type cluster_flavor_specs: str
        :param license_scope_type: **参数解释**：当前环境导入的license支持创建的作业类型。 **取值范围**：可选值如下：   - single：标识只支持创建单训练、单推理的资源池   - multi：表示支持创建训推共池。
        :type license_scope_type: str
        :param node_os_version_support: **参数解释**：支持选择的节点镜像版本列表。
        :type node_os_version_support: list[:class:`huaweicloudsdkmodelarts.v1.OsVersion`]
        :param volume_types: **参数解释**：支持的磁盘类型。
        :type volume_types: list[str]
        :param pool_scope_plugins: **参数解释**：资源池作业类型相关配置信息。
        :type pool_scope_plugins: list[:class:`huaweicloudsdkmodelarts.v1.PoolScopePlugin`]
        :param lite_cluster_support_cce_versions: 参数解释：创建lite cluster支持选择的cce集群版本列表。 取值范围：不涉及。
        :type lite_cluster_support_cce_versions: list[str]
        :param auto_recovery_defaults: 
        :type auto_recovery_defaults: :class:`huaweicloudsdkmodelarts.v1.IdleAutoRecoveryDefaults`
        """
        
        super().__init__()

        self._network_cidrs = None
        self._network_quota = None
        self._network_subnet_types = None
        self._pool_quota = None
        self._pool_high_available = None
        self._max_pool_flavors = None
        self._cluster_flavor_specs = None
        self._license_scope_type = None
        self._node_os_version_support = None
        self._volume_types = None
        self._pool_scope_plugins = None
        self._lite_cluster_support_cce_versions = None
        self._auto_recovery_defaults = None
        self.discriminator = None

        if network_cidrs is not None:
            self.network_cidrs = network_cidrs
        if network_quota is not None:
            self.network_quota = network_quota
        if network_subnet_types is not None:
            self.network_subnet_types = network_subnet_types
        if pool_quota is not None:
            self.pool_quota = pool_quota
        if pool_high_available is not None:
            self.pool_high_available = pool_high_available
        if max_pool_flavors is not None:
            self.max_pool_flavors = max_pool_flavors
        if cluster_flavor_specs is not None:
            self.cluster_flavor_specs = cluster_flavor_specs
        if license_scope_type is not None:
            self.license_scope_type = license_scope_type
        if node_os_version_support is not None:
            self.node_os_version_support = node_os_version_support
        if volume_types is not None:
            self.volume_types = volume_types
        if pool_scope_plugins is not None:
            self.pool_scope_plugins = pool_scope_plugins
        if lite_cluster_support_cce_versions is not None:
            self.lite_cluster_support_cce_versions = lite_cluster_support_cce_versions
        if auto_recovery_defaults is not None:
            self.auto_recovery_defaults = auto_recovery_defaults

    @property
    def network_cidrs(self):
        r"""Gets the network_cidrs of this ShowOsConfigResponse.

        **参数解释**：网络配置项。

        :return: The network_cidrs of this ShowOsConfigResponse.
        :rtype: list[str]
        """
        return self._network_cidrs

    @network_cidrs.setter
    def network_cidrs(self, network_cidrs):
        r"""Sets the network_cidrs of this ShowOsConfigResponse.

        **参数解释**：网络配置项。

        :param network_cidrs: The network_cidrs of this ShowOsConfigResponse.
        :type network_cidrs: list[str]
        """
        self._network_cidrs = network_cidrs

    @property
    def network_quota(self):
        r"""Gets the network_quota of this ShowOsConfigResponse.

        **参数解释**：用户可创建网络个数配额。 **取值范围**：不涉及

        :return: The network_quota of this ShowOsConfigResponse.
        :rtype: int
        """
        return self._network_quota

    @network_quota.setter
    def network_quota(self, network_quota):
        r"""Sets the network_quota of this ShowOsConfigResponse.

        **参数解释**：用户可创建网络个数配额。 **取值范围**：不涉及

        :param network_quota: The network_quota of this ShowOsConfigResponse.
        :type network_quota: int
        """
        self._network_quota = network_quota

    @property
    def network_subnet_types(self):
        r"""Gets the network_subnet_types of this ShowOsConfigResponse.

        **参数解释**：可选的网络子网类型列表。

        :return: The network_subnet_types of this ShowOsConfigResponse.
        :rtype: list[str]
        """
        return self._network_subnet_types

    @network_subnet_types.setter
    def network_subnet_types(self, network_subnet_types):
        r"""Sets the network_subnet_types of this ShowOsConfigResponse.

        **参数解释**：可选的网络子网类型列表。

        :param network_subnet_types: The network_subnet_types of this ShowOsConfigResponse.
        :type network_subnet_types: list[str]
        """
        self._network_subnet_types = network_subnet_types

    @property
    def pool_quota(self):
        r"""Gets the pool_quota of this ShowOsConfigResponse.

        **参数解释**：用户可创建资源池个数配额。 **取值范围**：不涉及

        :return: The pool_quota of this ShowOsConfigResponse.
        :rtype: int
        """
        return self._pool_quota

    @pool_quota.setter
    def pool_quota(self, pool_quota):
        r"""Sets the pool_quota of this ShowOsConfigResponse.

        **参数解释**：用户可创建资源池个数配额。 **取值范围**：不涉及

        :param pool_quota: The pool_quota of this ShowOsConfigResponse.
        :type pool_quota: int
        """
        self._pool_quota = pool_quota

    @property
    def pool_high_available(self):
        r"""Gets the pool_high_available of this ShowOsConfigResponse.

        **参数解释**：当前环境/局点是否支持创建高可用资源池。 **取值范围**： - true：支持 - false：不支持

        :return: The pool_high_available of this ShowOsConfigResponse.
        :rtype: bool
        """
        return self._pool_high_available

    @pool_high_available.setter
    def pool_high_available(self, pool_high_available):
        r"""Sets the pool_high_available of this ShowOsConfigResponse.

        **参数解释**：当前环境/局点是否支持创建高可用资源池。 **取值范围**： - true：支持 - false：不支持

        :param pool_high_available: The pool_high_available of this ShowOsConfigResponse.
        :type pool_high_available: bool
        """
        self._pool_high_available = pool_high_available

    @property
    def max_pool_flavors(self):
        r"""Gets the max_pool_flavors of this ShowOsConfigResponse.

        **参数解释**：资源池支持包含的最多的资源规格数量。 **取值范围**：不涉及。

        :return: The max_pool_flavors of this ShowOsConfigResponse.
        :rtype: int
        """
        return self._max_pool_flavors

    @max_pool_flavors.setter
    def max_pool_flavors(self, max_pool_flavors):
        r"""Sets the max_pool_flavors of this ShowOsConfigResponse.

        **参数解释**：资源池支持包含的最多的资源规格数量。 **取值范围**：不涉及。

        :param max_pool_flavors: The max_pool_flavors of this ShowOsConfigResponse.
        :type max_pool_flavors: int
        """
        self._max_pool_flavors = max_pool_flavors

    @property
    def cluster_flavor_specs(self):
        r"""Gets the cluster_flavor_specs of this ShowOsConfigResponse.

        **参数解释**：k8s集群管理节点规格列表。 **取值范围**：不涉及。

        :return: The cluster_flavor_specs of this ShowOsConfigResponse.
        :rtype: str
        """
        return self._cluster_flavor_specs

    @cluster_flavor_specs.setter
    def cluster_flavor_specs(self, cluster_flavor_specs):
        r"""Sets the cluster_flavor_specs of this ShowOsConfigResponse.

        **参数解释**：k8s集群管理节点规格列表。 **取值范围**：不涉及。

        :param cluster_flavor_specs: The cluster_flavor_specs of this ShowOsConfigResponse.
        :type cluster_flavor_specs: str
        """
        self._cluster_flavor_specs = cluster_flavor_specs

    @property
    def license_scope_type(self):
        r"""Gets the license_scope_type of this ShowOsConfigResponse.

        **参数解释**：当前环境导入的license支持创建的作业类型。 **取值范围**：可选值如下：   - single：标识只支持创建单训练、单推理的资源池   - multi：表示支持创建训推共池。

        :return: The license_scope_type of this ShowOsConfigResponse.
        :rtype: str
        """
        return self._license_scope_type

    @license_scope_type.setter
    def license_scope_type(self, license_scope_type):
        r"""Sets the license_scope_type of this ShowOsConfigResponse.

        **参数解释**：当前环境导入的license支持创建的作业类型。 **取值范围**：可选值如下：   - single：标识只支持创建单训练、单推理的资源池   - multi：表示支持创建训推共池。

        :param license_scope_type: The license_scope_type of this ShowOsConfigResponse.
        :type license_scope_type: str
        """
        self._license_scope_type = license_scope_type

    @property
    def node_os_version_support(self):
        r"""Gets the node_os_version_support of this ShowOsConfigResponse.

        **参数解释**：支持选择的节点镜像版本列表。

        :return: The node_os_version_support of this ShowOsConfigResponse.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.OsVersion`]
        """
        return self._node_os_version_support

    @node_os_version_support.setter
    def node_os_version_support(self, node_os_version_support):
        r"""Sets the node_os_version_support of this ShowOsConfigResponse.

        **参数解释**：支持选择的节点镜像版本列表。

        :param node_os_version_support: The node_os_version_support of this ShowOsConfigResponse.
        :type node_os_version_support: list[:class:`huaweicloudsdkmodelarts.v1.OsVersion`]
        """
        self._node_os_version_support = node_os_version_support

    @property
    def volume_types(self):
        r"""Gets the volume_types of this ShowOsConfigResponse.

        **参数解释**：支持的磁盘类型。

        :return: The volume_types of this ShowOsConfigResponse.
        :rtype: list[str]
        """
        return self._volume_types

    @volume_types.setter
    def volume_types(self, volume_types):
        r"""Sets the volume_types of this ShowOsConfigResponse.

        **参数解释**：支持的磁盘类型。

        :param volume_types: The volume_types of this ShowOsConfigResponse.
        :type volume_types: list[str]
        """
        self._volume_types = volume_types

    @property
    def pool_scope_plugins(self):
        r"""Gets the pool_scope_plugins of this ShowOsConfigResponse.

        **参数解释**：资源池作业类型相关配置信息。

        :return: The pool_scope_plugins of this ShowOsConfigResponse.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.PoolScopePlugin`]
        """
        return self._pool_scope_plugins

    @pool_scope_plugins.setter
    def pool_scope_plugins(self, pool_scope_plugins):
        r"""Sets the pool_scope_plugins of this ShowOsConfigResponse.

        **参数解释**：资源池作业类型相关配置信息。

        :param pool_scope_plugins: The pool_scope_plugins of this ShowOsConfigResponse.
        :type pool_scope_plugins: list[:class:`huaweicloudsdkmodelarts.v1.PoolScopePlugin`]
        """
        self._pool_scope_plugins = pool_scope_plugins

    @property
    def lite_cluster_support_cce_versions(self):
        r"""Gets the lite_cluster_support_cce_versions of this ShowOsConfigResponse.

        参数解释：创建lite cluster支持选择的cce集群版本列表。 取值范围：不涉及。

        :return: The lite_cluster_support_cce_versions of this ShowOsConfigResponse.
        :rtype: list[str]
        """
        return self._lite_cluster_support_cce_versions

    @lite_cluster_support_cce_versions.setter
    def lite_cluster_support_cce_versions(self, lite_cluster_support_cce_versions):
        r"""Sets the lite_cluster_support_cce_versions of this ShowOsConfigResponse.

        参数解释：创建lite cluster支持选择的cce集群版本列表。 取值范围：不涉及。

        :param lite_cluster_support_cce_versions: The lite_cluster_support_cce_versions of this ShowOsConfigResponse.
        :type lite_cluster_support_cce_versions: list[str]
        """
        self._lite_cluster_support_cce_versions = lite_cluster_support_cce_versions

    @property
    def auto_recovery_defaults(self):
        r"""Gets the auto_recovery_defaults of this ShowOsConfigResponse.

        :return: The auto_recovery_defaults of this ShowOsConfigResponse.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.IdleAutoRecoveryDefaults`
        """
        return self._auto_recovery_defaults

    @auto_recovery_defaults.setter
    def auto_recovery_defaults(self, auto_recovery_defaults):
        r"""Sets the auto_recovery_defaults of this ShowOsConfigResponse.

        :param auto_recovery_defaults: The auto_recovery_defaults of this ShowOsConfigResponse.
        :type auto_recovery_defaults: :class:`huaweicloudsdkmodelarts.v1.IdleAutoRecoveryDefaults`
        """
        self._auto_recovery_defaults = auto_recovery_defaults

    def to_dict(self):
        import warnings
        warnings.warn("ShowOsConfigResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ShowOsConfigResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
