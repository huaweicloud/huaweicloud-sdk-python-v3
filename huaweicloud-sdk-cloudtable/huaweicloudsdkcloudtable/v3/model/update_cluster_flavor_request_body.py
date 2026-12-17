# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateClusterFlavorRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'target_flavor': 'str',
        'restart_mode': 'str'
    }

    attribute_map = {
        'target_flavor': 'target_flavor',
        'restart_mode': 'restart_mode'
    }

    def __init__(self, target_flavor=None, restart_mode=None):
        r"""UpdateClusterFlavorRequestBody

        The model defined in huaweicloud sdk

        :param target_flavor: **参数解释**：变更后的节点规格，例如 8U32G。 **约束限制**：必填，不允许空白；须为当前引擎支持的规格，非法取值返回错误。 **取值范围**：长度 1-255，只允许字母和数字。 **默认取值**：不涉及。
        :type target_flavor: str
        :param restart_mode: **参数解释**：规格变更完成后的重启方式。 **约束限制**：可选，不传等价于 full_restart。 各引擎支持情况：clickhouse 仅支持 full_restart，传 rolling_restart 返回 CloudTable.0001， 错误信息中会指明当前引擎不支持滚动规格变更，建议改用 full_restart 或省略本字段； doris、hbase、starrocks 支持 rolling_restart。 使用 rolling_restart 时还受以下限制：存算分离模式（compute_storage_mode 为 cloud）不支持，返回 CloudTable.0001， 错误信息中会指明存算分离模式不支持滚动规格变更； starrocks 需项目级滚动规格变更开关已开启，节点数不满足滚动要求时返回 CloudTable.4439；hbase 的 hmaster 备节点不参与规格变更。 **取值范围**：full_restart（一次性重启集群全部节点）、rolling_restart（逐节点重启，重启期间其余节点继续对外提供服务）。 **默认取值**：full_restart。
        :type restart_mode: str
        """
        
        

        self._target_flavor = None
        self._restart_mode = None
        self.discriminator = None

        self.target_flavor = target_flavor
        if restart_mode is not None:
            self.restart_mode = restart_mode

    @property
    def target_flavor(self):
        r"""Gets the target_flavor of this UpdateClusterFlavorRequestBody.

        **参数解释**：变更后的节点规格，例如 8U32G。 **约束限制**：必填，不允许空白；须为当前引擎支持的规格，非法取值返回错误。 **取值范围**：长度 1-255，只允许字母和数字。 **默认取值**：不涉及。

        :return: The target_flavor of this UpdateClusterFlavorRequestBody.
        :rtype: str
        """
        return self._target_flavor

    @target_flavor.setter
    def target_flavor(self, target_flavor):
        r"""Sets the target_flavor of this UpdateClusterFlavorRequestBody.

        **参数解释**：变更后的节点规格，例如 8U32G。 **约束限制**：必填，不允许空白；须为当前引擎支持的规格，非法取值返回错误。 **取值范围**：长度 1-255，只允许字母和数字。 **默认取值**：不涉及。

        :param target_flavor: The target_flavor of this UpdateClusterFlavorRequestBody.
        :type target_flavor: str
        """
        self._target_flavor = target_flavor

    @property
    def restart_mode(self):
        r"""Gets the restart_mode of this UpdateClusterFlavorRequestBody.

        **参数解释**：规格变更完成后的重启方式。 **约束限制**：可选，不传等价于 full_restart。 各引擎支持情况：clickhouse 仅支持 full_restart，传 rolling_restart 返回 CloudTable.0001， 错误信息中会指明当前引擎不支持滚动规格变更，建议改用 full_restart 或省略本字段； doris、hbase、starrocks 支持 rolling_restart。 使用 rolling_restart 时还受以下限制：存算分离模式（compute_storage_mode 为 cloud）不支持，返回 CloudTable.0001， 错误信息中会指明存算分离模式不支持滚动规格变更； starrocks 需项目级滚动规格变更开关已开启，节点数不满足滚动要求时返回 CloudTable.4439；hbase 的 hmaster 备节点不参与规格变更。 **取值范围**：full_restart（一次性重启集群全部节点）、rolling_restart（逐节点重启，重启期间其余节点继续对外提供服务）。 **默认取值**：full_restart。

        :return: The restart_mode of this UpdateClusterFlavorRequestBody.
        :rtype: str
        """
        return self._restart_mode

    @restart_mode.setter
    def restart_mode(self, restart_mode):
        r"""Sets the restart_mode of this UpdateClusterFlavorRequestBody.

        **参数解释**：规格变更完成后的重启方式。 **约束限制**：可选，不传等价于 full_restart。 各引擎支持情况：clickhouse 仅支持 full_restart，传 rolling_restart 返回 CloudTable.0001， 错误信息中会指明当前引擎不支持滚动规格变更，建议改用 full_restart 或省略本字段； doris、hbase、starrocks 支持 rolling_restart。 使用 rolling_restart 时还受以下限制：存算分离模式（compute_storage_mode 为 cloud）不支持，返回 CloudTable.0001， 错误信息中会指明存算分离模式不支持滚动规格变更； starrocks 需项目级滚动规格变更开关已开启，节点数不满足滚动要求时返回 CloudTable.4439；hbase 的 hmaster 备节点不参与规格变更。 **取值范围**：full_restart（一次性重启集群全部节点）、rolling_restart（逐节点重启，重启期间其余节点继续对外提供服务）。 **默认取值**：full_restart。

        :param restart_mode: The restart_mode of this UpdateClusterFlavorRequestBody.
        :type restart_mode: str
        """
        self._restart_mode = restart_mode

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
        if not isinstance(other, UpdateClusterFlavorRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
