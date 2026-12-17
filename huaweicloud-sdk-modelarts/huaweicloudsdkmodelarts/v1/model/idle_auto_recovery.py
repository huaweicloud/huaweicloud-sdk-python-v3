# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class IdleAutoRecovery:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'actions': 'list[str]',
        'mode': 'str',
        'pod_black_list': 'list[str]',
        'namespace_black_list': 'list[str]'
    }

    attribute_map = {
        'actions': 'actions',
        'mode': 'mode',
        'pod_black_list': 'podBlackList',
        'namespace_black_list': 'namespaceBlackList'
    }

    def __init__(self, actions=None, mode=None, pod_black_list=None, namespace_black_list=None):
        r"""IdleAutoRecovery

        The model defined in huaweicloud sdk

        :param actions: **参数解释**：自动授权的维修动作列表。节点故障产生计划事件时，若计划事件类型在列表中则自动授权。 **取值范围**：可选值如下：   - node_reboot：节点重启   - system_maintenance：系统维修   - localdisk_recovery：本地盘恢复
        :type actions: list[str]
        :param mode: **参数解释**：自动授权触发模式。 **取值范围**：可选值如下：  - idle：空闲时自动授权，节点无业务负载时才触发
        :type mode: str
        :param pod_black_list: **参数解释**：用户自定义 Pod 名称黑名单列表。名称包含此处字符串的 Pod 不纳入无业务判定范围。 **取值范围**：Pod 名称仅支持小写字母、数字、中划线和点号，以字母或数字开头和结尾，最长 253 个字符 **约束限制**：用户自定义黑名单字段最多可配置 maxBlackListItems 项，默认10项。
        :type pod_black_list: list[str]
        :param namespace_black_list: **参数解释**：用户自定义命名空间黑名单列表。黑名单内命名空间的 Pod 不参与空闲判定。 **取值范围**：命名空间仅支持小写字母、数字和中划线，以字母或数字开头和结尾，最长 63 个字符 **约束限制**：用户自定义黑名单字段最多可配置 maxBlackListItems 项。默认10项。
        :type namespace_black_list: list[str]
        """
        
        

        self._actions = None
        self._mode = None
        self._pod_black_list = None
        self._namespace_black_list = None
        self.discriminator = None

        self.actions = actions
        self.mode = mode
        if pod_black_list is not None:
            self.pod_black_list = pod_black_list
        if namespace_black_list is not None:
            self.namespace_black_list = namespace_black_list

    @property
    def actions(self):
        r"""Gets the actions of this IdleAutoRecovery.

        **参数解释**：自动授权的维修动作列表。节点故障产生计划事件时，若计划事件类型在列表中则自动授权。 **取值范围**：可选值如下：   - node_reboot：节点重启   - system_maintenance：系统维修   - localdisk_recovery：本地盘恢复

        :return: The actions of this IdleAutoRecovery.
        :rtype: list[str]
        """
        return self._actions

    @actions.setter
    def actions(self, actions):
        r"""Sets the actions of this IdleAutoRecovery.

        **参数解释**：自动授权的维修动作列表。节点故障产生计划事件时，若计划事件类型在列表中则自动授权。 **取值范围**：可选值如下：   - node_reboot：节点重启   - system_maintenance：系统维修   - localdisk_recovery：本地盘恢复

        :param actions: The actions of this IdleAutoRecovery.
        :type actions: list[str]
        """
        self._actions = actions

    @property
    def mode(self):
        r"""Gets the mode of this IdleAutoRecovery.

        **参数解释**：自动授权触发模式。 **取值范围**：可选值如下：  - idle：空闲时自动授权，节点无业务负载时才触发

        :return: The mode of this IdleAutoRecovery.
        :rtype: str
        """
        return self._mode

    @mode.setter
    def mode(self, mode):
        r"""Sets the mode of this IdleAutoRecovery.

        **参数解释**：自动授权触发模式。 **取值范围**：可选值如下：  - idle：空闲时自动授权，节点无业务负载时才触发

        :param mode: The mode of this IdleAutoRecovery.
        :type mode: str
        """
        self._mode = mode

    @property
    def pod_black_list(self):
        r"""Gets the pod_black_list of this IdleAutoRecovery.

        **参数解释**：用户自定义 Pod 名称黑名单列表。名称包含此处字符串的 Pod 不纳入无业务判定范围。 **取值范围**：Pod 名称仅支持小写字母、数字、中划线和点号，以字母或数字开头和结尾，最长 253 个字符 **约束限制**：用户自定义黑名单字段最多可配置 maxBlackListItems 项，默认10项。

        :return: The pod_black_list of this IdleAutoRecovery.
        :rtype: list[str]
        """
        return self._pod_black_list

    @pod_black_list.setter
    def pod_black_list(self, pod_black_list):
        r"""Sets the pod_black_list of this IdleAutoRecovery.

        **参数解释**：用户自定义 Pod 名称黑名单列表。名称包含此处字符串的 Pod 不纳入无业务判定范围。 **取值范围**：Pod 名称仅支持小写字母、数字、中划线和点号，以字母或数字开头和结尾，最长 253 个字符 **约束限制**：用户自定义黑名单字段最多可配置 maxBlackListItems 项，默认10项。

        :param pod_black_list: The pod_black_list of this IdleAutoRecovery.
        :type pod_black_list: list[str]
        """
        self._pod_black_list = pod_black_list

    @property
    def namespace_black_list(self):
        r"""Gets the namespace_black_list of this IdleAutoRecovery.

        **参数解释**：用户自定义命名空间黑名单列表。黑名单内命名空间的 Pod 不参与空闲判定。 **取值范围**：命名空间仅支持小写字母、数字和中划线，以字母或数字开头和结尾，最长 63 个字符 **约束限制**：用户自定义黑名单字段最多可配置 maxBlackListItems 项。默认10项。

        :return: The namespace_black_list of this IdleAutoRecovery.
        :rtype: list[str]
        """
        return self._namespace_black_list

    @namespace_black_list.setter
    def namespace_black_list(self, namespace_black_list):
        r"""Sets the namespace_black_list of this IdleAutoRecovery.

        **参数解释**：用户自定义命名空间黑名单列表。黑名单内命名空间的 Pod 不参与空闲判定。 **取值范围**：命名空间仅支持小写字母、数字和中划线，以字母或数字开头和结尾，最长 63 个字符 **约束限制**：用户自定义黑名单字段最多可配置 maxBlackListItems 项。默认10项。

        :param namespace_black_list: The namespace_black_list of this IdleAutoRecovery.
        :type namespace_black_list: list[str]
        """
        self._namespace_black_list = namespace_black_list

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
        if not isinstance(other, IdleAutoRecovery):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
