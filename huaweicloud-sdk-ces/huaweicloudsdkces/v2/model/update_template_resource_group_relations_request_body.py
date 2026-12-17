# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateTemplateResourceGroupRelationsRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'resource_group_ids': 'list[str]',
        'inherit_notification': 'InheritNotification'
    }

    attribute_map = {
        'resource_group_ids': 'resource_group_ids',
        'inherit_notification': 'inherit_notification'
    }

    def __init__(self, resource_group_ids=None, inherit_notification=None):
        r"""UpdateTemplateResourceGroupRelationsRequestBody

        The model defined in huaweicloud sdk

        :param resource_group_ids: **参数解释**： 资源分组ID列表。 **约束限制**： 资源分组ID最少为1个，不超过100个。 
        :type resource_group_ids: list[str]
        :param inherit_notification: 
        :type inherit_notification: :class:`huaweicloudsdkces.v2.InheritNotification`
        """
        
        

        self._resource_group_ids = None
        self._inherit_notification = None
        self.discriminator = None

        self.resource_group_ids = resource_group_ids
        if inherit_notification is not None:
            self.inherit_notification = inherit_notification

    @property
    def resource_group_ids(self):
        r"""Gets the resource_group_ids of this UpdateTemplateResourceGroupRelationsRequestBody.

        **参数解释**： 资源分组ID列表。 **约束限制**： 资源分组ID最少为1个，不超过100个。 

        :return: The resource_group_ids of this UpdateTemplateResourceGroupRelationsRequestBody.
        :rtype: list[str]
        """
        return self._resource_group_ids

    @resource_group_ids.setter
    def resource_group_ids(self, resource_group_ids):
        r"""Sets the resource_group_ids of this UpdateTemplateResourceGroupRelationsRequestBody.

        **参数解释**： 资源分组ID列表。 **约束限制**： 资源分组ID最少为1个，不超过100个。 

        :param resource_group_ids: The resource_group_ids of this UpdateTemplateResourceGroupRelationsRequestBody.
        :type resource_group_ids: list[str]
        """
        self._resource_group_ids = resource_group_ids

    @property
    def inherit_notification(self):
        r"""Gets the inherit_notification of this UpdateTemplateResourceGroupRelationsRequestBody.

        :return: The inherit_notification of this UpdateTemplateResourceGroupRelationsRequestBody.
        :rtype: :class:`huaweicloudsdkces.v2.InheritNotification`
        """
        return self._inherit_notification

    @inherit_notification.setter
    def inherit_notification(self, inherit_notification):
        r"""Sets the inherit_notification of this UpdateTemplateResourceGroupRelationsRequestBody.

        :param inherit_notification: The inherit_notification of this UpdateTemplateResourceGroupRelationsRequestBody.
        :type inherit_notification: :class:`huaweicloudsdkces.v2.InheritNotification`
        """
        self._inherit_notification = inherit_notification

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
        if not isinstance(other, UpdateTemplateResourceGroupRelationsRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
