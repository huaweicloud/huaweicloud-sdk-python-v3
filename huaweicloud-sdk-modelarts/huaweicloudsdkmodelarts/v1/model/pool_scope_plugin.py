# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class PoolScopePlugin:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'scope': 'str',
        'plugins': 'list[str]',
        'external_dependency': 'bool',
        'support_retry': 'bool',
        'reserved_network_cidr': 'list[str]'
    }

    attribute_map = {
        'scope': 'scope',
        'plugins': 'plugins',
        'external_dependency': 'externalDependency',
        'support_retry': 'supportRetry',
        'reserved_network_cidr': 'reservedNetworkCidr'
    }

    def __init__(self, scope=None, plugins=None, external_dependency=None, support_retry=None, reserved_network_cidr=None):
        r"""PoolScopePlugin

        The model defined in huaweicloud sdk

        :param scope: **参数解释**：作业类型。 **取值范围**：可选值如下：   - Train：训练作业   - Infer：推理作业   - [Notebook：Notebook作业](tag:hc)   - [X-Infer：Kubeinfer作业](tag:hc)   - [X-Infer2.0: 推理2.0 X-In作业](tag:hcs)
        :type scope: str
        :param plugins: **参数解释**：插件列表。
        :type plugins: list[str]
        :param external_dependency: **参数解释**：是否有外部依赖。 **取值范围**：可选值如下：   - false： 启用该作业类型没有外部依赖。   - true：启用该作业类型有外部依赖。
        :type external_dependency: bool
        :param support_retry: **参数解释**：是否支持失败重试。 **取值范围**：可选值如下：   - false：不支持。   - true：支持。
        :type support_retry: bool
        :param reserved_network_cidr: **参数解释**：保留网段。
        :type reserved_network_cidr: list[str]
        """
        
        

        self._scope = None
        self._plugins = None
        self._external_dependency = None
        self._support_retry = None
        self._reserved_network_cidr = None
        self.discriminator = None

        self.scope = scope
        if plugins is not None:
            self.plugins = plugins
        if external_dependency is not None:
            self.external_dependency = external_dependency
        if support_retry is not None:
            self.support_retry = support_retry
        if reserved_network_cidr is not None:
            self.reserved_network_cidr = reserved_network_cidr

    @property
    def scope(self):
        r"""Gets the scope of this PoolScopePlugin.

        **参数解释**：作业类型。 **取值范围**：可选值如下：   - Train：训练作业   - Infer：推理作业   - [Notebook：Notebook作业](tag:hc)   - [X-Infer：Kubeinfer作业](tag:hc)   - [X-Infer2.0: 推理2.0 X-In作业](tag:hcs)

        :return: The scope of this PoolScopePlugin.
        :rtype: str
        """
        return self._scope

    @scope.setter
    def scope(self, scope):
        r"""Sets the scope of this PoolScopePlugin.

        **参数解释**：作业类型。 **取值范围**：可选值如下：   - Train：训练作业   - Infer：推理作业   - [Notebook：Notebook作业](tag:hc)   - [X-Infer：Kubeinfer作业](tag:hc)   - [X-Infer2.0: 推理2.0 X-In作业](tag:hcs)

        :param scope: The scope of this PoolScopePlugin.
        :type scope: str
        """
        self._scope = scope

    @property
    def plugins(self):
        r"""Gets the plugins of this PoolScopePlugin.

        **参数解释**：插件列表。

        :return: The plugins of this PoolScopePlugin.
        :rtype: list[str]
        """
        return self._plugins

    @plugins.setter
    def plugins(self, plugins):
        r"""Sets the plugins of this PoolScopePlugin.

        **参数解释**：插件列表。

        :param plugins: The plugins of this PoolScopePlugin.
        :type plugins: list[str]
        """
        self._plugins = plugins

    @property
    def external_dependency(self):
        r"""Gets the external_dependency of this PoolScopePlugin.

        **参数解释**：是否有外部依赖。 **取值范围**：可选值如下：   - false： 启用该作业类型没有外部依赖。   - true：启用该作业类型有外部依赖。

        :return: The external_dependency of this PoolScopePlugin.
        :rtype: bool
        """
        return self._external_dependency

    @external_dependency.setter
    def external_dependency(self, external_dependency):
        r"""Sets the external_dependency of this PoolScopePlugin.

        **参数解释**：是否有外部依赖。 **取值范围**：可选值如下：   - false： 启用该作业类型没有外部依赖。   - true：启用该作业类型有外部依赖。

        :param external_dependency: The external_dependency of this PoolScopePlugin.
        :type external_dependency: bool
        """
        self._external_dependency = external_dependency

    @property
    def support_retry(self):
        r"""Gets the support_retry of this PoolScopePlugin.

        **参数解释**：是否支持失败重试。 **取值范围**：可选值如下：   - false：不支持。   - true：支持。

        :return: The support_retry of this PoolScopePlugin.
        :rtype: bool
        """
        return self._support_retry

    @support_retry.setter
    def support_retry(self, support_retry):
        r"""Sets the support_retry of this PoolScopePlugin.

        **参数解释**：是否支持失败重试。 **取值范围**：可选值如下：   - false：不支持。   - true：支持。

        :param support_retry: The support_retry of this PoolScopePlugin.
        :type support_retry: bool
        """
        self._support_retry = support_retry

    @property
    def reserved_network_cidr(self):
        r"""Gets the reserved_network_cidr of this PoolScopePlugin.

        **参数解释**：保留网段。

        :return: The reserved_network_cidr of this PoolScopePlugin.
        :rtype: list[str]
        """
        return self._reserved_network_cidr

    @reserved_network_cidr.setter
    def reserved_network_cidr(self, reserved_network_cidr):
        r"""Sets the reserved_network_cidr of this PoolScopePlugin.

        **参数解释**：保留网段。

        :param reserved_network_cidr: The reserved_network_cidr of this PoolScopePlugin.
        :type reserved_network_cidr: list[str]
        """
        self._reserved_network_cidr = reserved_network_cidr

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
        if not isinstance(other, PoolScopePlugin):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
