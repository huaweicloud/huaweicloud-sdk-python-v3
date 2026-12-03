# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ResourceInstanceListQueryRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'without_any_tag': 'bool',
        'tags': 'list[FilterTag]',
        'matches': 'list[Match]'
    }

    attribute_map = {
        'without_any_tag': 'without_any_tag',
        'tags': 'tags',
        'matches': 'matches'
    }

    def __init__(self, without_any_tag=None, tags=None, matches=None):
        r"""ResourceInstanceListQueryRequestBody

        The model defined in huaweicloud sdk

        :param without_any_tag: **参数解释**: 是否仅查询未绑定任何标签的资源。 **约束限制**: 为 true 时返回所有不带标签的资源，此时忽略 tags 字段；为 false 或未指定时该条件不生效。 **取值范围**:  - true：仅查询未绑定任何标签的资源。 - false：查询所有资源。  **默认取值**: false。 
        :type without_any_tag: bool
        :param tags: **参数解释**: 按标签过滤资源。 **约束限制**: 最多指定 20 个标签键，每个键下最多 64 个取值；多个标签键之间为“与”关系，同一键下多个取值为“或”关系；若某键的 values 为空数组，表示仅按该键是否存在进行过滤。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type tags: list[:class:`huaweicloudsdkaics.v2.FilterTag`]
        :param matches: **参数解释**: 按资源名称或资源 ID 等属性进行附加匹配，可与标签条件组合使用。 **约束限制**: key 仅支持 resource_name 或 resource_id，且不可重复（resource_name、resource_id 各自最多出现一次）。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type matches: list[:class:`huaweicloudsdkaics.v2.Match`]
        """
        
        

        self._without_any_tag = None
        self._tags = None
        self._matches = None
        self.discriminator = None

        if without_any_tag is not None:
            self.without_any_tag = without_any_tag
        if tags is not None:
            self.tags = tags
        if matches is not None:
            self.matches = matches

    @property
    def without_any_tag(self):
        r"""Gets the without_any_tag of this ResourceInstanceListQueryRequestBody.

        **参数解释**: 是否仅查询未绑定任何标签的资源。 **约束限制**: 为 true 时返回所有不带标签的资源，此时忽略 tags 字段；为 false 或未指定时该条件不生效。 **取值范围**:  - true：仅查询未绑定任何标签的资源。 - false：查询所有资源。  **默认取值**: false。 

        :return: The without_any_tag of this ResourceInstanceListQueryRequestBody.
        :rtype: bool
        """
        return self._without_any_tag

    @without_any_tag.setter
    def without_any_tag(self, without_any_tag):
        r"""Sets the without_any_tag of this ResourceInstanceListQueryRequestBody.

        **参数解释**: 是否仅查询未绑定任何标签的资源。 **约束限制**: 为 true 时返回所有不带标签的资源，此时忽略 tags 字段；为 false 或未指定时该条件不生效。 **取值范围**:  - true：仅查询未绑定任何标签的资源。 - false：查询所有资源。  **默认取值**: false。 

        :param without_any_tag: The without_any_tag of this ResourceInstanceListQueryRequestBody.
        :type without_any_tag: bool
        """
        self._without_any_tag = without_any_tag

    @property
    def tags(self):
        r"""Gets the tags of this ResourceInstanceListQueryRequestBody.

        **参数解释**: 按标签过滤资源。 **约束限制**: 最多指定 20 个标签键，每个键下最多 64 个取值；多个标签键之间为“与”关系，同一键下多个取值为“或”关系；若某键的 values 为空数组，表示仅按该键是否存在进行过滤。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The tags of this ResourceInstanceListQueryRequestBody.
        :rtype: list[:class:`huaweicloudsdkaics.v2.FilterTag`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this ResourceInstanceListQueryRequestBody.

        **参数解释**: 按标签过滤资源。 **约束限制**: 最多指定 20 个标签键，每个键下最多 64 个取值；多个标签键之间为“与”关系，同一键下多个取值为“或”关系；若某键的 values 为空数组，表示仅按该键是否存在进行过滤。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param tags: The tags of this ResourceInstanceListQueryRequestBody.
        :type tags: list[:class:`huaweicloudsdkaics.v2.FilterTag`]
        """
        self._tags = tags

    @property
    def matches(self):
        r"""Gets the matches of this ResourceInstanceListQueryRequestBody.

        **参数解释**: 按资源名称或资源 ID 等属性进行附加匹配，可与标签条件组合使用。 **约束限制**: key 仅支持 resource_name 或 resource_id，且不可重复（resource_name、resource_id 各自最多出现一次）。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The matches of this ResourceInstanceListQueryRequestBody.
        :rtype: list[:class:`huaweicloudsdkaics.v2.Match`]
        """
        return self._matches

    @matches.setter
    def matches(self, matches):
        r"""Sets the matches of this ResourceInstanceListQueryRequestBody.

        **参数解释**: 按资源名称或资源 ID 等属性进行附加匹配，可与标签条件组合使用。 **约束限制**: key 仅支持 resource_name 或 resource_id，且不可重复（resource_name、resource_id 各自最多出现一次）。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param matches: The matches of this ResourceInstanceListQueryRequestBody.
        :type matches: list[:class:`huaweicloudsdkaics.v2.Match`]
        """
        self._matches = matches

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
        if not isinstance(other, ResourceInstanceListQueryRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
