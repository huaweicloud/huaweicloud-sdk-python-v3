# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowTaskPathTreeRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'x_language': 'str',
        'project_id': 'str',
        'task_id': 'str',
        'current_path': 'str',
        'offset': 'int',
        'limit': 'int'
    }

    attribute_map = {
        'x_language': 'X-Language',
        'project_id': 'project_id',
        'task_id': 'task_id',
        'current_path': 'current_path',
        'offset': 'offset',
        'limit': 'limit'
    }

    def __init__(self, x_language=None, project_id=None, task_id=None, current_path=None, offset=None, limit=None):
        r"""ShowTaskPathTreeRequest

        The model defined in huaweicloud sdk

        :param x_language: **参数解释：** 语言，决定响应以哪种语言返回。 **约束限制：** 不涉及。 **取值范围：** - zh-cn：中文。 - en-us：英文。 **默认取值：** zh-cn。
        :type x_language: str
        :param project_id: 项目id
        :type project_id: str
        :param task_id: 任务id
        :type task_id: str
        :param current_path: 目录或文件的路径
        :type current_path: str
        :param offset: 分页索引，偏移量
        :type offset: int
        :param limit: 每页显示的数量,每页最多显示1000条
        :type limit: int
        """
        
        

        self._x_language = None
        self._project_id = None
        self._task_id = None
        self._current_path = None
        self._offset = None
        self._limit = None
        self.discriminator = None

        if x_language is not None:
            self.x_language = x_language
        self.project_id = project_id
        self.task_id = task_id
        if current_path is not None:
            self.current_path = current_path
        if offset is not None:
            self.offset = offset
        if limit is not None:
            self.limit = limit

    @property
    def x_language(self):
        r"""Gets the x_language of this ShowTaskPathTreeRequest.

        **参数解释：** 语言，决定响应以哪种语言返回。 **约束限制：** 不涉及。 **取值范围：** - zh-cn：中文。 - en-us：英文。 **默认取值：** zh-cn。

        :return: The x_language of this ShowTaskPathTreeRequest.
        :rtype: str
        """
        return self._x_language

    @x_language.setter
    def x_language(self, x_language):
        r"""Sets the x_language of this ShowTaskPathTreeRequest.

        **参数解释：** 语言，决定响应以哪种语言返回。 **约束限制：** 不涉及。 **取值范围：** - zh-cn：中文。 - en-us：英文。 **默认取值：** zh-cn。

        :param x_language: The x_language of this ShowTaskPathTreeRequest.
        :type x_language: str
        """
        self._x_language = x_language

    @property
    def project_id(self):
        r"""Gets the project_id of this ShowTaskPathTreeRequest.

        项目id

        :return: The project_id of this ShowTaskPathTreeRequest.
        :rtype: str
        """
        return self._project_id

    @project_id.setter
    def project_id(self, project_id):
        r"""Sets the project_id of this ShowTaskPathTreeRequest.

        项目id

        :param project_id: The project_id of this ShowTaskPathTreeRequest.
        :type project_id: str
        """
        self._project_id = project_id

    @property
    def task_id(self):
        r"""Gets the task_id of this ShowTaskPathTreeRequest.

        任务id

        :return: The task_id of this ShowTaskPathTreeRequest.
        :rtype: str
        """
        return self._task_id

    @task_id.setter
    def task_id(self, task_id):
        r"""Sets the task_id of this ShowTaskPathTreeRequest.

        任务id

        :param task_id: The task_id of this ShowTaskPathTreeRequest.
        :type task_id: str
        """
        self._task_id = task_id

    @property
    def current_path(self):
        r"""Gets the current_path of this ShowTaskPathTreeRequest.

        目录或文件的路径

        :return: The current_path of this ShowTaskPathTreeRequest.
        :rtype: str
        """
        return self._current_path

    @current_path.setter
    def current_path(self, current_path):
        r"""Sets the current_path of this ShowTaskPathTreeRequest.

        目录或文件的路径

        :param current_path: The current_path of this ShowTaskPathTreeRequest.
        :type current_path: str
        """
        self._current_path = current_path

    @property
    def offset(self):
        r"""Gets the offset of this ShowTaskPathTreeRequest.

        分页索引，偏移量

        :return: The offset of this ShowTaskPathTreeRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ShowTaskPathTreeRequest.

        分页索引，偏移量

        :param offset: The offset of this ShowTaskPathTreeRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def limit(self):
        r"""Gets the limit of this ShowTaskPathTreeRequest.

        每页显示的数量,每页最多显示1000条

        :return: The limit of this ShowTaskPathTreeRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ShowTaskPathTreeRequest.

        每页显示的数量,每页最多显示1000条

        :param limit: The limit of this ShowTaskPathTreeRequest.
        :type limit: int
        """
        self._limit = limit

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
        if not isinstance(other, ShowTaskPathTreeRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
