# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class IdleAutoRecoveryDefaults:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'namespace_black_list': 'list[str]',
        'pod_black_list': 'list[str]',
        'exclude_daemon_set': 'bool',
        'max_black_list_items': 'int'
    }

    attribute_map = {
        'namespace_black_list': 'namespaceBlackList',
        'pod_black_list': 'podBlackList',
        'exclude_daemon_set': 'excludeDaemonSet',
        'max_black_list_items': 'maxBlackListItems'
    }

    def __init__(self, namespace_black_list=None, pod_black_list=None, exclude_daemon_set=None, max_black_list_items=None):
        r"""IdleAutoRecoveryDefaults

        The model defined in huaweicloud sdk

        :param namespace_black_list: **参数解释**：命名空间黑名单列表，黑名单内命名空间的 Pod 不参与空闲判定。
        :type namespace_black_list: list[str]
        :param pod_black_list: **参数解释**：Pod 名称黑名单列表，名称包含此处字段的 Pod 不参与空闲判定。
        :type pod_black_list: list[str]
        :param exclude_daemon_set: **参数解释**：是否排除 DaemonSet Pod（不参与空闲判定）。 **取值范围**：可选值如下：  - true：排除，DaemonSet Pod 作为系统Pod，不参与空闲判定。  - false：不排除，DaemonSet Pod 作为业务Pod，参与空闲判定。
        :type exclude_daemon_set: bool
        :param max_black_list_items: **参数解释**：用户新增配置的黑名单最大条目数。默认为10项。
        :type max_black_list_items: int
        """
        
        

        self._namespace_black_list = None
        self._pod_black_list = None
        self._exclude_daemon_set = None
        self._max_black_list_items = None
        self.discriminator = None

        if namespace_black_list is not None:
            self.namespace_black_list = namespace_black_list
        if pod_black_list is not None:
            self.pod_black_list = pod_black_list
        if exclude_daemon_set is not None:
            self.exclude_daemon_set = exclude_daemon_set
        if max_black_list_items is not None:
            self.max_black_list_items = max_black_list_items

    @property
    def namespace_black_list(self):
        r"""Gets the namespace_black_list of this IdleAutoRecoveryDefaults.

        **参数解释**：命名空间黑名单列表，黑名单内命名空间的 Pod 不参与空闲判定。

        :return: The namespace_black_list of this IdleAutoRecoveryDefaults.
        :rtype: list[str]
        """
        return self._namespace_black_list

    @namespace_black_list.setter
    def namespace_black_list(self, namespace_black_list):
        r"""Sets the namespace_black_list of this IdleAutoRecoveryDefaults.

        **参数解释**：命名空间黑名单列表，黑名单内命名空间的 Pod 不参与空闲判定。

        :param namespace_black_list: The namespace_black_list of this IdleAutoRecoveryDefaults.
        :type namespace_black_list: list[str]
        """
        self._namespace_black_list = namespace_black_list

    @property
    def pod_black_list(self):
        r"""Gets the pod_black_list of this IdleAutoRecoveryDefaults.

        **参数解释**：Pod 名称黑名单列表，名称包含此处字段的 Pod 不参与空闲判定。

        :return: The pod_black_list of this IdleAutoRecoveryDefaults.
        :rtype: list[str]
        """
        return self._pod_black_list

    @pod_black_list.setter
    def pod_black_list(self, pod_black_list):
        r"""Sets the pod_black_list of this IdleAutoRecoveryDefaults.

        **参数解释**：Pod 名称黑名单列表，名称包含此处字段的 Pod 不参与空闲判定。

        :param pod_black_list: The pod_black_list of this IdleAutoRecoveryDefaults.
        :type pod_black_list: list[str]
        """
        self._pod_black_list = pod_black_list

    @property
    def exclude_daemon_set(self):
        r"""Gets the exclude_daemon_set of this IdleAutoRecoveryDefaults.

        **参数解释**：是否排除 DaemonSet Pod（不参与空闲判定）。 **取值范围**：可选值如下：  - true：排除，DaemonSet Pod 作为系统Pod，不参与空闲判定。  - false：不排除，DaemonSet Pod 作为业务Pod，参与空闲判定。

        :return: The exclude_daemon_set of this IdleAutoRecoveryDefaults.
        :rtype: bool
        """
        return self._exclude_daemon_set

    @exclude_daemon_set.setter
    def exclude_daemon_set(self, exclude_daemon_set):
        r"""Sets the exclude_daemon_set of this IdleAutoRecoveryDefaults.

        **参数解释**：是否排除 DaemonSet Pod（不参与空闲判定）。 **取值范围**：可选值如下：  - true：排除，DaemonSet Pod 作为系统Pod，不参与空闲判定。  - false：不排除，DaemonSet Pod 作为业务Pod，参与空闲判定。

        :param exclude_daemon_set: The exclude_daemon_set of this IdleAutoRecoveryDefaults.
        :type exclude_daemon_set: bool
        """
        self._exclude_daemon_set = exclude_daemon_set

    @property
    def max_black_list_items(self):
        r"""Gets the max_black_list_items of this IdleAutoRecoveryDefaults.

        **参数解释**：用户新增配置的黑名单最大条目数。默认为10项。

        :return: The max_black_list_items of this IdleAutoRecoveryDefaults.
        :rtype: int
        """
        return self._max_black_list_items

    @max_black_list_items.setter
    def max_black_list_items(self, max_black_list_items):
        r"""Sets the max_black_list_items of this IdleAutoRecoveryDefaults.

        **参数解释**：用户新增配置的黑名单最大条目数。默认为10项。

        :param max_black_list_items: The max_black_list_items of this IdleAutoRecoveryDefaults.
        :type max_black_list_items: int
        """
        self._max_black_list_items = max_black_list_items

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
        if not isinstance(other, IdleAutoRecoveryDefaults):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
